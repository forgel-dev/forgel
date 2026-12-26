import json
import os
import sys
import tempfile
import threading
import time
import unittest
from collections import deque
from pathlib import Path
from unittest import mock

from forgel import command_output, watchdog
from forgel.model import ModelError, ModelMessage, ModelUnavailable
from forgel.watchdog import (
    CallContext,
    Diagnoser,
    ProcessObserver,
    Verdict,
    WatchedModelClient,
    _cpu_seconds,
    _sample_tree,
)


def _env(**values: str) -> dict[str, str]:
    merged = dict(os.environ)
    merged.update(values)
    return merged


class FakeJudge:
    """A judge the test drives, recording what it was given."""

    def __init__(self, verdicts, delay: float = 0.0, on_call=None) -> None:
        self.verdicts = deque(verdicts)
        self.delay = delay
        self.on_call = on_call
        self.calls: list[tuple[CallContext, dict]] = []

    def __call__(self, context, evidence):
        if self.delay:
            time.sleep(self.delay)
        self.calls.append((context, dict(evidence)))
        if self.on_call is not None:
            self.on_call()
        if not self.verdicts:
            return None
        return self.verdicts.popleft()


def _python(code: str) -> list[str]:
    return [sys.executable, "-c", code]


class WatchedCommandTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.cwd = Path(self.tmp.name)

    def run_watched(self, argv, judge, log=None, env=None, preserve=None):
        settings = {
            "FORGEL_WATCHDOG_AFTER": "0.2",
            "FORGEL_WATCHDOG_INTERVAL": "0.2",
        }
        settings.update(env or {})
        with mock.patch.dict(os.environ, settings):
            return watchdog.run_command(
                argv,
                cwd=self.cwd,
                env=_env(),
                context=CallContext(
                    kind="command",
                    caller="test",
                    detail=" ".join(argv),
                    cwd=str(self.cwd),
                ),
                diagnoser=judge,
                log=log,
                preserve=preserve,
            )

    def test_a_fast_command_runs_without_the_judge(self) -> None:
        judge = FakeJudge([])
        code, output = self.run_watched(
            _python("print('ok')"), judge=judge
        )
        self.assertEqual(code, 0)
        self.assertIn("ok", output)
        self.assertEqual(judge.calls, [])

    def test_a_long_output_is_delivered_whole(self) -> None:
        body = (
            "BEGIN-MARKER-"
            + "x" * 300_000
            + "-MIDDLE-MARKER-"
            + "y" * 10_000
            + "-TAIL-MARKER"
        )
        argv = _python(
            "import sys; sys.stdout.write("
            "'BEGIN-MARKER-' + 'x' * 300000 + '-MIDDLE-MARKER-' "
            "+ 'y' * 10000 + '-TAIL-MARKER')"
        )
        code, output = self.run_watched(argv, judge=FakeJudge([]))
        self.assertEqual(code, 0)
        self.assertEqual(output, body)
        self.assertIn("BEGIN-MARKER-", output)
        self.assertIn("-MIDDLE-MARKER-", output)
        self.assertTrue(output.endswith("-TAIL-MARKER"))
        self.assertEqual(
            self.run_watched(argv, judge=FakeJudge([])), (code, output)
        )

    def test_a_failed_command_keeps_its_complete_output_as_an_artifact(
        self,
    ) -> None:
        store = command_output.CommandOutputStore(self.cwd / "outputs")
        argv = _python(
            "import sys; sys.stdout.write("
            "'BEGIN-MARKER-' + 'x' * 300000 + '-TAIL-MARKER'); "
            "sys.exit(3)"
        )
        code, output = self.run_watched(
            argv, judge=FakeJudge([]), preserve=store
        )
        self.assertEqual(code, 3)
        self.assertTrue(output.endswith("-TAIL-MARKER"))
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        self.assertEqual(store.read(artifact), output)
        last = store.page(artifact, store.pages(artifact))
        self.assertIn("-TAIL-MARKER", last)

    def test_a_successful_long_command_keeps_its_complete_output(self) -> None:
        store = command_output.CommandOutputStore(self.cwd / "outputs")
        argv = _python(
            "import sys; sys.stdout.write("
            "'BEGIN-MARKER-' + 'x' * 300000 + '-MIDDLE-MARKER-' "
            "+ 'y' * 10000 + '-TAIL-MARKER')"
        )
        code, output = self.run_watched(
            argv, judge=FakeJudge([]), preserve=store
        )
        self.assertEqual(code, 0)
        self.assertTrue(output.endswith("-TAIL-MARKER"))
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        kept = store.read(artifact)
        self.assertEqual(kept, output)
        self.assertIn("BEGIN-MARKER-", kept)
        self.assertIn("-MIDDLE-MARKER-", kept)
        total = store.pages(artifact)
        self.assertGreater(total, 1)
        self.assertIn(
            "-TAIL-MARKER", store.page(artifact, total)
        )
        self.assertEqual(
            "".join(
                store.page(artifact, number)
                for number in range(1, total + 1)
            ),
            output,
        )

    def test_a_successful_short_command_leaves_no_artifact(self) -> None:
        store = command_output.CommandOutputStore(self.cwd / "outputs")
        code, _output = self.run_watched(
            _python("print('ok')"), judge=FakeJudge([]), preserve=store
        )
        self.assertEqual(code, 0)
        self.assertEqual(store.artifacts(), [])

    def test_a_hung_command_returns_the_output_captured_up_to_the_stop(
        self,
    ) -> None:
        store = command_output.CommandOutputStore(self.cwd / "outputs")
        argv = _python(
            "import sys, time; sys.stdout.write("
            "'BEGIN-MARKER-' + 'x' * 300000 + '-HUNG-TAIL-MARKER'); "
            "sys.stdout.flush(); time.sleep(30.0)"
        )
        judge = FakeJudge([Verdict(hung=True, reason="no progress")], delay=0.5)
        code, output = self.run_watched(argv, judge=judge, preserve=store)
        self.assertEqual(code, 137)
        self.assertIn("the watchdog stopped the command", output)
        self.assertIn("BEGIN-MARKER-", output)
        self.assertIn("-HUNG-TAIL-MARKER", output)
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        self.assertTrue(store.read(artifact).endswith("-HUNG-TAIL-MARKER"))

    def test_a_hung_command_is_stopped_with_the_judges_reason(self) -> None:
        judge = FakeJudge([Verdict(hung=True, reason="no progress")])
        started = time.monotonic()
        code, output = self.run_watched(
            _python("import time; time.sleep(30.0)"),
            judge=judge,
        )
        self.assertEqual(code, 137)
        self.assertIn("the watchdog stopped the command", output)
        self.assertIn("no progress", output)
        self.assertIn("Diagnostics", output)
        self.assertIn("busy_process", output)
        self.assertIn("process_tree", output)
        self.assertLess(time.monotonic() - started, 10)
        self.assertTrue(judge.calls)
        context, evidence = judge.calls[0]
        self.assertEqual(context.kind, "command")
        self.assertEqual(context.caller, "test")
        self.assertIn("sleep(30.0)", context.detail)
        self.assertGreater(int(evidence["pid"]), 0)
        self.assertIn("ps", evidence)
        self.assertIn("process_tree", evidence)
        self.assertIn(int(evidence["pid"]), evidence["pids"])

    def test_a_command_judged_alive_keeps_running_until_it_ends(self) -> None:
        judged = self.cwd / "judged"
        judge = FakeJudge(
            [
                Verdict(hung=False, reason="still running"),
                Verdict(hung=False, reason="still running"),
                Verdict(hung=False, reason="still running"),
            ],
            on_call=lambda: judged.touch(exist_ok=True),
        )
        # The command ends only once the judge has seen it, so the test can
        # never lose the race against the first judging sample.
        code, output = self.run_watched(
            _python(
                "import pathlib, time\n"
                f"judged = pathlib.Path({str(judged)!r})\n"
                "deadline = time.monotonic() + 60\n"
                "while not judged.exists() and time.monotonic() < deadline:\n"
                "    time.sleep(0.02)\n"
                "print('done')\n"
            ),
            judge=judge,
        )
        self.assertEqual(code, 0)
        self.assertIn("done", output)
        self.assertGreaterEqual(len(judge.calls), 1)

    def test_a_judge_that_cannot_answer_does_not_stop_the_call(self) -> None:
        judge = FakeJudge([])
        code, output = self.run_watched(
            _python("import time; time.sleep(0.7); print('done')"),
            judge=judge,
        )
        self.assertEqual(code, 0)
        self.assertIn("done", output)

    def test_a_judge_that_never_answers_stops_the_command(self) -> None:
        judge = FakeJudge([])
        started = time.monotonic()
        with mock.patch.dict(
            os.environ, {"FORGEL_WATCHDOG_NO_VERDICT": "2"}
        ):
            code, output = self.run_watched(
                _python("import time; time.sleep(30.0)"),
                judge=judge,
            )
        self.assertEqual(code, 137)
        self.assertIn("the watchdog stopped the command", output)
        self.assertIn("did not answer", output)
        self.assertLess(time.monotonic() - started, 10.0)

    def test_five_calls_without_an_answer_stop_the_command_as_unavailable(
        self,
    ) -> None:
        judge = FakeJudge([], delay=0.01)
        code, output = self.run_watched(
            _python("import time; time.sleep(30.0)"),
            judge=judge,
            env={
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        )
        self.assertEqual(code, 137)
        self.assertIn("the watchdog stopped the command", output)
        self.assertIn("model is unavailable", output)
        self.assertIn("did not answer", output)
        self.assertNotIn("the watchdog stopped the command: hung", output)
        self.assertEqual(len(judge.calls), 5)

    def test_answers_without_a_verdict_are_asked_again_and_never_counted(
        self,
    ) -> None:
        judge = FakeJudge(
            [
                watchdog.UnusableVerdict(f"bad answer {index}")
                for index in range(8)
            ]
            + [Verdict(hung=True, reason="truly hung")]
        )
        started = time.monotonic()
        code, output = self.run_watched(
            _python("import time; time.sleep(30.0)"),
            judge=judge,
            env={
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        )
        self.assertEqual(code, 137)
        self.assertIn("truly hung", output)
        self.assertNotIn("did not answer", output)
        self.assertEqual(len(judge.calls), 9)
        self.assertLess(time.monotonic() - started, 5.0)

    def test_repeated_answers_without_a_verdict_never_stop_a_running_command(
        self,
    ) -> None:
        gate = self.cwd / "enough-bad-answers"
        times: list[float] = []
        seen: list[dict] = []

        class Judge:
            def __init__(self) -> None:
                self.calls = 0

            def __call__(self, context, evidence):
                self.calls += 1
                times.append(time.monotonic())
                seen.append(dict(evidence))
                if self.calls == 8:
                    gate.write_text("done", encoding="utf-8")
                return watchdog.UnusableVerdict(
                    f"still no verdict {self.calls}"
                )

        code, output = self.run_watched(
            _python(
                "import pathlib, sys, time\n"
                f"gate = pathlib.Path({str(gate)!r})\n"
                "deadline = time.monotonic() + 30\n"
                "while not gate.exists() and time.monotonic() < deadline:\n"
                "    sys.stdout.write('tick\\n')\n"
                "    sys.stdout.flush()\n"
                "    time.sleep(0.02)\n"
                "print('done')\n"
            ),
            judge=Judge(),
            env={
                "FORGEL_WATCHDOG_AFTER": "0.2",
                "FORGEL_WATCHDOG_INTERVAL": "0.1",
            },
        )
        self.assertEqual(code, 0)
        self.assertIn("done", output)
        self.assertNotIn("the watchdog stopped the command", output)
        self.assertGreaterEqual(len(seen), 8, len(seen))
        # Re-asks are spaced by the configured interval, never a tight loop,
        # and every ask sees fresh facts about the call.
        span = times[7] - times[0]
        self.assertGreaterEqual(span, 7 * 0.1 * 0.5)
        self.assertGreater(
            float(seen[-1]["elapsed_seconds"]),
            float(seen[0]["elapsed_seconds"]),
        )
        self.assertTrue(
            all(
                int(item.get("output_growth_bytes") or 0) > 0
                for item in seen
            ),
            [item.get("output_growth_bytes") for item in seen],
        )

    def test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks(
        self,
    ) -> None:
        times: list[float] = []
        seen: list[dict] = []

        class Judge:
            def __init__(self) -> None:
                self.calls = 0

            def __call__(self, context, evidence):
                self.calls += 1
                times.append(time.monotonic())
                seen.append(dict(evidence))
                if self.calls <= 4:
                    return watchdog.UnusableVerdict("sloppy answer")
                growth = int(evidence.get("output_growth_bytes") or 0)
                return Verdict(
                    hung=growth <= 0,
                    reason="no new output" if growth <= 0 else "output growing",
                )

        code, output = self.run_watched(
            _python(
                "import sys, time\n"
                "deadline = time.monotonic() + 1.0\n"
                "while time.monotonic() < deadline:\n"
                "    sys.stdout.write('tick\\n')\n"
                "    sys.stdout.flush()\n"
                "    time.sleep(0.02)\n"
                "print('done')\n"
            ),
            judge=Judge(),
            env={
                "FORGEL_WATCHDOG_AFTER": "0.2",
                "FORGEL_WATCHDOG_INTERVAL": "0.1",
            },
        )
        self.assertEqual(code, 0)
        self.assertIn("done", output)
        self.assertNotIn("the watchdog stopped the command", output)
        self.assertGreaterEqual(len(seen), 5)
        self.assertLess(
            float(seen[0]["elapsed_seconds"]),
            float(seen[4]["elapsed_seconds"]),
        )
        span = times[4] - times[0]
        self.assertGreaterEqual(span, 4 * 0.1 * 0.5)
        for item in seen:
            self.assertGreater(int(item.get("output_growth_bytes") or 0), 0)

    def test_a_valid_verdict_clears_the_count_of_unanswered_calls(
        self,
    ) -> None:
        gate = self.cwd / "unanswered-sequence-done"
        outcomes = (
            [None] * 4
            + [Verdict(hung=False, reason="alive again")]
            + [None] * 4
        )

        class SequenceJudge:
            def __init__(self) -> None:
                self.calls = 0

            def __call__(self, context, evidence):
                self.calls += 1
                index = min(self.calls - 1, len(outcomes) - 1)
                if self.calls == 9:
                    gate.write_text("done", encoding="utf-8")
                return outcomes[index]

        judge = SequenceJudge()
        code, output = self.run_watched(
            _python(
                "import pathlib, time\n"
                f"gate = pathlib.Path({str(gate)!r})\n"
                "deadline = time.monotonic() + 30\n"
                "while not gate.exists() and time.monotonic() < deadline:\n"
                "    time.sleep(0.02)\n"
                "print('done')\n"
            ),
            judge=judge,
            env={
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        )
        self.assertEqual(code, 0)
        self.assertIn("done", output)
        self.assertEqual(judge.calls, 9)

    def test_a_command_that_ended_before_the_stopping_check_is_not_stopped(
        self,
    ) -> None:
        gate = self.cwd / "ended-before-the-stopping-check"
        judge = FakeJudge([])
        checks = {"count": 0}

        def end_the_command(*_args, **_kwargs):
            checks["count"] += 1
            if checks["count"] == 2:
                gate.write_text("done", encoding="utf-8")
                time.sleep(0.6)
            return {}

        with mock.patch.dict(
            os.environ, {"FORGEL_WATCHDOG_NO_VERDICT": "2"}
        ), mock.patch.object(watchdog, "process_state", end_the_command):
            code, output = self.run_watched(
                _python(
                    "import pathlib, time\n"
                    f"gate = pathlib.Path({str(gate)!r})\n"
                    "deadline = time.monotonic() + 30\n"
                    "while not gate.exists() and time.monotonic() < deadline:\n"
                    "    time.sleep(0.02)\n"
                    "print('done')\n"
                ),
                judge=judge,
                env={
                    "FORGEL_WATCHDOG_AFTER": "0.05",
                    "FORGEL_WATCHDOG_INTERVAL": "0.05",
                },
            )
        self.assertEqual(code, 0)
        self.assertIn("done", output)
        self.assertEqual(len(judge.calls), 1)

    def test_a_verdict_is_written_to_the_log(self) -> None:
        judge = FakeJudge([Verdict(hung=False, reason="still working")])
        lines: list[str] = []
        code, output = self.run_watched(
            _python("import time; time.sleep(0.6); print('done')"),
            judge=judge,
            log=lines.append,
        )
        self.assertEqual(code, 0)
        self.assertTrue(
            any(
                "[watchdog] alive" in line
                and "still working" in line
                for line in lines
            ),
            lines,
        )

    def test_the_lock_is_renewed_before_the_judge(self) -> None:
        order: list[str] = []
        watchdog.set_lock_renewer(lambda: order.append("renew"))
        self.addCleanup(watchdog.set_lock_renewer, None)
        judge = FakeJudge(
            [Verdict(hung=False, reason="working")],
            on_call=lambda: order.append("judge"),
        )
        code, output = self.run_watched(
            _python("import time; time.sleep(0.6); print('done')"),
            judge=judge,
        )
        self.assertEqual(code, 0)
        self.assertIn("renew", order)
        self.assertIn("judge", order)
        self.assertLess(order.index("renew"), order.index("judge"))

    def test_the_lock_is_renewed_without_a_judge(self) -> None:
        calls: list[int] = []
        watchdog.set_lock_renewer(lambda: calls.append(1))
        self.addCleanup(watchdog.set_lock_renewer, None)
        code, output = self.run_watched(
            _python("print('ok')"), judge=None
        )
        self.assertEqual(code, 0)
        self.assertTrue(calls)

    def test_the_judge_sees_the_busiest_process_stack(self) -> None:
        judge = FakeJudge([Verdict(hung=True, reason="spinning")])
        with mock.patch.object(
            watchdog, "stack_sample", return_value="loop frame"
        ):
            code, output = self.run_watched(
                _python("while True: pass"), judge=judge
            )
        self.assertEqual(code, 137)
        self.assertIn("spinning", output)
        context, evidence = judge.calls[0]
        self.assertIn("busy_process", evidence)
        self.assertEqual(
            evidence["busy_process"]["stack"], "loop frame"
        )

    def test_the_judge_sees_the_output_the_command_produced(self) -> None:
        judge = FakeJudge([Verdict(hung=True, reason="waited after output")])
        code, _ = self.run_watched(
            _python(
                "import sys, time; "
                "sys.stdout.write('progress made'); sys.stdout.flush(); "
                "time.sleep(30.0)"
            ),
            judge=judge,
        )
        self.assertEqual(code, 137)
        context, evidence = judge.calls[0]
        self.assertIn("progress made", evidence["output_tail"])

    def test_a_command_is_judged_while_its_first_sample_is_outstanding(
        self,
    ) -> None:
        # Sampling the process tree never answers before the judgement, so no
        # sample of the command has landed when the judge is due: the command
        # is judged anyway, and on the watched process itself.
        late = threading.Event()
        self.addCleanup(late.set)

        def never_ready(pid: int) -> dict:
            late.wait(60)
            return {}

        judge = FakeJudge(
            [Verdict(hung=True, reason="no progress")],
            on_call=late.set,
        )
        lines: list[str] = []
        with mock.patch.object(
            watchdog, "_sample_tree", never_ready
        ), mock.patch.object(
            watchdog, "stack_sample", return_value="waiting frame"
        ):
            code, output = self.run_watched(
                _python("import time; time.sleep(30.0)"),
                judge=judge,
                log=lines.append,
            )
        self.assertEqual(code, 137)
        self.assertIn("no progress", output)
        self.assertTrue(judge.calls, "the judgement waited for a sample")
        self.assertTrue(
            any(
                "[watchdog] hung" in line and "no progress" in line
                for line in lines
            ),
            lines,
        )
        context, evidence = judge.calls[0]
        self.assertIn('"samples":[]', evidence["process_tree"])
        self.assertEqual(evidence["busy_process"]["pid"], evidence["pid"])
        self.assertEqual(evidence["busy_process"]["stack"], "waiting frame")
        self.assertEqual(evidence["pids"], [evidence["pid"]])

    def test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded(
        self,
    ) -> None:
        order: list[str] = []
        lines: list[str] = []
        stop = watchdog.ProcessObserver.stop

        def recorded_stop(observer: ProcessObserver) -> None:
            order.append("stop")
            stop(observer)

        judge = FakeJudge(
            [Verdict(hung=True, reason="made no progress")],
            on_call=lambda: order.append("judge"),
        )
        with mock.patch.object(
            watchdog.ProcessObserver, "stop", recorded_stop
        ):
            code, output = self.run_watched(
                _python("import time; time.sleep(30.0)"),
                judge=judge,
                log=lines.append,
            )
        self.assertEqual(code, 137)
        self.assertEqual(order[:2], ["judge", "stop"])
        self.assertTrue(
            any(
                "[watchdog] hung" in line and "made no progress" in line
                for line in lines
            ),
            lines,
        )

    def test_evidence_collection_fits_one_check_cycle(self) -> None:
        # One inspection of the command never answers. It is left out of the
        # check that asked for it instead of postponing the judgement, so the
        # judgement happens at its scheduled check and the check after it is
        # judged in turn.
        late = threading.Event()
        self.addCleanup(late.set)
        inspect = watchdog._run_inspection

        def slow_inspection(argv, timeout: float = 8.0) -> str:
            if list(argv)[:1] == ["lsof"]:
                late.wait(60)
                return "too late to be evidence"
            return inspect(argv, timeout=timeout)

        asked: list[float] = []
        started = time.monotonic()
        judge = FakeJudge(
            [
                Verdict(hung=False, reason="still working"),
                Verdict(hung=True, reason="could not be inspected"),
            ],
            on_call=lambda: asked.append(time.monotonic() - started),
        )
        with mock.patch.object(
            watchdog, "_run_inspection", slow_inspection
        ):
            code, output = self.run_watched(
                _python("import time; time.sleep(30.0)"), judge=judge
            )
        self.assertLess(asked[0], 5.0)
        self.assertEqual(code, 137)
        self.assertIn("could not be inspected", output)
        self.assertGreaterEqual(len(asked), 2)
        self.assertLess(asked[1] - asked[0], 5.0)
        for context, evidence in judge.calls:
            self.assertNotIn("too late to be evidence", json.dumps(evidence))
            self.assertIn("ps", evidence)
            self.assertIn("output_tail", evidence)
            self.assertIn("process_tree", evidence)


class GuardedCallProgressTest(unittest.TestCase):
    def test_the_judge_sees_the_calls_own_transfer_progress(self) -> None:
        seen: list[dict] = []
        read_marked = threading.Event()

        def judge(context, evidence):  # type: ignore[no-untyped-def]
            seen.append(evidence)
            if len(seen) == 1:
                # The second sample is taken only after the call has recorded
                # the read it made, so the samples cannot race the worker.
                read_marked.wait(60)
            return None

        def wait_for_samples(count: int) -> None:
            # The call stays alive until the watcher has sampled it, so a slow
            # first sample cannot make the call end before it is judged.
            deadline = time.monotonic() + 60
            while len(seen) < count and time.monotonic() < deadline:
                time.sleep(0.01)

        def call():  # type: ignore[no-untyped-def]
            progress = watchdog.current_progress()
            self.assertIsNotNone(progress)
            progress.track()
            progress.mark_written(12)
            wait_for_samples(1)
            progress.mark_read(7)
            read_marked.set()
            wait_for_samples(2)
            return "answer"

        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        ):
            answer = watchdog.guard_call(
                call,
                CallContext(
                    kind="model",
                    caller="test",
                    detail="a model call",
                ),
                judge,
            )
        self.assertEqual(answer, "answer")
        self.assertTrue(seen)
        tracked = [
            item["call_progress"]
            for item in seen
            if item.get("call_progress", {}).get("tracked")
        ]
        self.assertTrue(tracked)
        self.assertEqual(tracked[0]["bytes_written"], 12)
        self.assertIn("idle_seconds", tracked[0])
        self.assertIn(7, [item["bytes_read"] for item in tracked])

    def test_a_tracked_call_whose_bytes_stop_moving_is_stopped(self) -> None:
        seen: list[dict] = []

        def judge(context, evidence):  # type: ignore[no-untyped-def]
            progress = evidence["call_progress"]
            seen.append(progress)
            if len(seen) < 2:
                return None
            # The counters did not move between the samples: the call is
            # frozen even though the process is still alive.
            return Verdict(hung=True, reason="the transfers stopped")

        def call():  # type: ignore[no-untyped-def]
            progress = watchdog.current_progress()
            self.assertIsNotNone(progress)
            progress.track()
            progress.mark_written(10)
            # The counters stay frozen while the call waits for the judge to
            # take two samples of them.
            deadline = time.monotonic() + 60
            while len(seen) < 2 and time.monotonic() < deadline:
                time.sleep(0.01)
            return "too late"

        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        ):
            with self.assertRaises(watchdog.WatchdogStopped):
                watchdog.guard_call(
                    call,
                    CallContext(
                        kind="model",
                        caller="test",
                        detail="a model call",
                    ),
                    judge,
                )
        self.assertGreaterEqual(len(seen), 2)
        self.assertTrue(all(item["tracked"] for item in seen))
        self.assertEqual(seen[0]["bytes_written"], 10)
        self.assertEqual(seen[-1]["bytes_written"], 10)
        self.assertGreaterEqual(
            seen[-1]["idle_seconds"], seen[0]["idle_seconds"]
        )


class ProcessTreeTest(unittest.TestCase):
    def test_network_bytes_are_attributed_to_their_process(self) -> None:
        output = (
            "Proto Recv-Q Send-Q Local Foreign (state) rxbytes txbytes "
            "rhiwat shiwat pid epid\n"
            "tcp4 0 0 10.0.0.1.5000 1.2.3.4.443 ESTABLISHED "
            "120 3400 131072 180920 123 0 00102\n"
        )
        with mock.patch.object(
            watchdog, "_run_inspection", return_value=output
        ), mock.patch.object(
            watchdog.sys, "platform", "darwin"
        ):
            usage = watchdog._network_by_pid()
        self.assertEqual(usage[123]["bytes_received"], 120)
        self.assertEqual(usage[123]["bytes_sent"], 3400)
        self.assertEqual(usage[123]["connections"], 1)

    def test_a_socket_without_an_owner_is_not_credited_to_a_process(
        self,
    ) -> None:
        # `ss -tinp` names the owner on the connection line and its byte
        # counters on the indented line below. A connection line without an
        # owner must not inherit the previous connection's process, or that
        # process would look like it is moving data when it is not.
        output = "\n".join(
            [
                "State Recv-Q Send-Q Local Address:Port Peer Address:Port",
                (
                    "ESTAB 0 0 127.0.0.1:8000 127.0.0.1:52000 "
                    'users:(("python",pid=123,fd=5))'
                ),
                "\t cubic bytes_sent:3400 bytes_received:120",
                "ESTAB 0 0 127.0.0.1:8001 127.0.0.1:52001",
                "\t cubic bytes_sent:9999 bytes_received:8888",
            ]
        )
        with mock.patch.object(
            watchdog, "_run_inspection", return_value=output
        ), mock.patch.object(
            watchdog.sys, "platform", "linux"
        ):
            usage = watchdog._network_by_pid()
        self.assertEqual(usage[123]["bytes_sent"], 3400)
        self.assertEqual(usage[123]["bytes_received"], 120)
        self.assertEqual(usage[123]["connections"], 1)

    def test_cpu_time_is_parsed_from_ps(self) -> None:
        self.assertEqual(_cpu_seconds("00:01"), 1.0)
        self.assertEqual(_cpu_seconds("1:02:03"), 3723.0)
        self.assertEqual(_cpu_seconds("2-01:00:00"), 176400.0)
        self.assertEqual(_cpu_seconds("garbage"), 0.0)

    def test_the_tree_is_recursive_and_excludes_strangers(self) -> None:
        table = "\n".join(
            [
                "  PID  PPID STAT     TIME     ELAPSED COMMAND",
                "  100     1 S      00:00:01  00:00:05 root",
                "  101   100 S      00:00:02  00:00:04 child",
                "  102   101 R      00:00:03  00:00:01 grandchild",
                "  200     1 S      00:00:01  00:00:05 other",
            ]
        )
        with mock.patch(
            "forgel.watchdog._run_inspection", return_value=table
        ):
            tree = _sample_tree(100)
        self.assertEqual(sorted(tree), [100, 101, 102])
        self.assertEqual(tree[102]["cpu"], 3.0)
        self.assertEqual(tree[101]["ppid"], 100)

    def test_the_observer_reports_changes_between_samples(self) -> None:
        first = {
            10: {"ppid": 1, "state": "S", "cpu": 1.0, "elapsed": "", "command": "root"},
            11: {"ppid": 10, "state": "S", "cpu": 1.0, "elapsed": "", "command": "child"},
        }
        second = {
            10: {"ppid": 1, "state": "S", "cpu": 1.5, "elapsed": "", "command": "root"},
            12: {"ppid": 10, "state": "R", "cpu": 0.5, "elapsed": "", "command": "new"},
        }
        observer = ProcessObserver(10)
        with mock.patch(
            "forgel.watchdog._sample_tree",
            side_effect=[first, second],
        ):
            observer._take()
            observer._take()
        sample = observer.history[-1]
        self.assertEqual(sample["processes"][10]["cpu_delta"], 0.5)
        self.assertTrue(sample["processes"][12]["new"])
        self.assertEqual(sample["exited"], [11])
        summary = observer.summary()
        self.assertIn('"samples"', summary)
        self.assertIn("cpu_delta", summary)


class SlowClient:
    supports_tools = False

    def __init__(
        self, seconds: float, answer: str = "answer", until=None
    ) -> None:
        self.seconds = seconds
        self.answer = answer
        self.until = until
        self.calls = 0

    def complete(self, messages, model=None):
        self.calls += 1
        if self.until is not None:
            self.until.wait(60)
        else:
            time.sleep(self.seconds)
        return self.answer


class WatchedModelClientTest(unittest.TestCase):
    def test_a_hung_model_call_is_stopped(self) -> None:
        release = threading.Event()
        self.addCleanup(release.set)
        judge = FakeJudge([Verdict(hung=True, reason="no reply")])
        client = WatchedModelClient(
            SlowClient(0.0, until=release), diagnoser=judge
        )
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.2",
                "FORGEL_WATCHDOG_INTERVAL": "0.2",
            },
        ):
            with self.assertRaises(ModelError) as caught:
                client.complete([ModelMessage("user", "hello")])
        self.assertIn("no reply", str(caught.exception))
        self.assertTrue(judge.calls)
        self.assertIn("messages=", judge.calls[0][0].detail)

    def test_a_call_judged_alive_is_judged_again_and_returns(self) -> None:
        judged = threading.Event()
        judge = FakeJudge(
            [Verdict(hung=False, reason="working")] * 5,
            on_call=judged.set,
        )
        client = WatchedModelClient(
            SlowClient(0.0, until=judged), diagnoser=judge
        )
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.2",
                "FORGEL_WATCHDOG_INTERVAL": "0.2",
            },
        ):
            answer = client.complete([ModelMessage("user", "hello")])
        self.assertEqual(answer, "answer")
        self.assertGreaterEqual(len(judge.calls), 1)

    def test_the_wrapper_delegates_the_inner_client(self) -> None:
        inner = SlowClient(0.0, answer="delegated")
        client = WatchedModelClient(inner, diagnoser=FakeJudge([]))
        self.assertEqual(
            client.complete([ModelMessage("user", "hi")]), "delegated"
        )
        self.assertIs(watchdog.diagnoser_from(client).client, inner)

    def test_a_verdict_renews_the_model_call_budget(self) -> None:
        class BudgetClient(SlowClient):
            def __init__(self, seconds: float, until=None) -> None:
                super().__init__(seconds, until=until)
                self.renewed = 0

            def renew_deadline(self) -> None:
                self.renewed += 1

        judged = threading.Event()
        inner = BudgetClient(0.0, until=judged)
        judge = FakeJudge(
            [Verdict(hung=False, reason="working")] * 5,
            on_call=judged.set,
        )
        client = WatchedModelClient(inner, diagnoser=judge)
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.2",
                "FORGEL_WATCHDOG_INTERVAL": "0.2",
            },
        ):
            self.assertEqual(
                client.complete([ModelMessage("user", "hello")]), "answer"
            )
        self.assertGreaterEqual(inner.renewed, 1)

    def test_answers_without_a_verdict_are_asked_again_on_the_model_path(
        self,
    ) -> None:
        valid = threading.Event()

        class Judge:
            def __init__(self) -> None:
                self.calls = 0

            def __call__(self, context, evidence):
                self.calls += 1
                if self.calls <= 8:
                    return watchdog.UnusableVerdict(f"bad answer {self.calls}")
                valid.set()
                return Verdict(hung=False, reason="alive")

        judge = Judge()
        client = WatchedModelClient(
            SlowClient(0.0, until=valid), diagnoser=judge
        )
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        ):
            answer = client.complete([ModelMessage("user", "hello")])
        self.assertEqual(answer, "answer")
        self.assertEqual(judge.calls, 9)

    def test_repeated_answers_without_a_verdict_never_stop_a_model_call(
        self,
    ) -> None:
        done = threading.Event()
        times: list[float] = []
        seen: list[dict] = []

        class Judge:
            def __init__(self) -> None:
                self.calls = 0

            def __call__(self, context, evidence):
                self.calls += 1
                times.append(time.monotonic())
                seen.append(dict(evidence))
                if self.calls == 8:
                    done.set()
                return watchdog.UnusableVerdict(
                    f"still no verdict {self.calls}"
                )

        client = WatchedModelClient(
            SlowClient(0.0, until=done, answer="finished"),
            diagnoser=Judge(),
        )
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.1",
            },
        ):
            answer = client.complete([ModelMessage("user", "hello")])
        self.assertEqual(answer, "finished")
        self.assertEqual(len(seen), 8, len(seen))
        # Re-asks are spaced by the configured interval and see fresh facts.
        span = times[-1] - times[0]
        self.assertGreaterEqual(span, 7 * 0.1 * 0.5)
        self.assertGreater(
            float(seen[-1]["elapsed_seconds"]),
            float(seen[0]["elapsed_seconds"]),
        )
        self.assertGreater(float(seen[-1]["since_last_check"]), 0.0)

    def test_repeated_answers_see_fresh_evidence_on_the_model_path(
        self,
    ) -> None:
        done = threading.Event()
        times: list[float] = []
        seen: list[dict] = []

        class Judge:
            def __init__(self) -> None:
                self.calls = 0

            def __call__(self, context, evidence):
                self.calls += 1
                times.append(time.monotonic())
                seen.append(dict(evidence))
                if self.calls <= 4:
                    return watchdog.UnusableVerdict("sloppy answer")
                done.set()
                return Verdict(hung=False, reason="alive")

        client = WatchedModelClient(
            SlowClient(0.0, until=done, answer="finished"),
            diagnoser=Judge(),
        )
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.1",
            },
        ):
            answer = client.complete([ModelMessage("user", "hello")])
        self.assertEqual(answer, "finished")
        self.assertEqual(len(seen), 5, len(seen))
        self.assertLess(
            float(seen[0]["elapsed_seconds"]),
            float(seen[4]["elapsed_seconds"]),
        )
        span = times[4] - times[0]
        self.assertGreaterEqual(span, 4 * 0.1 * 0.5)
        for item in seen:
            self.assertIn("call_progress", item)

    def test_five_calls_without_an_answer_stop_the_model_call_as_unavailable(
        self,
    ) -> None:
        release = threading.Event()
        self.addCleanup(release.set)
        judge = FakeJudge([], delay=0.01)
        client = WatchedModelClient(
            SlowClient(0.0, until=release), diagnoser=judge
        )
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        ):
            with self.assertRaises(ModelUnavailable) as caught:
                client.complete([ModelMessage("user", "hello")])
        self.assertEqual(len(judge.calls), 5)
        self.assertIn("model is unavailable", str(caught.exception))
        self.assertIn("did not answer", str(caught.exception))
        self.assertNotIsInstance(caught.exception, ModelError)

    def test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls(
        self,
    ) -> None:
        finished = threading.Event()
        outcomes = (
            [None] * 4
            + [Verdict(hung=False, reason="alive again")]
            + [None] * 4
        )

        class Judge:
            def __init__(self) -> None:
                self.calls = 0

            def __call__(self, context, evidence):
                self.calls += 1
                if self.calls == 9:
                    finished.set()
                index = min(self.calls - 1, len(outcomes) - 1)
                return outcomes[index]

        judge = Judge()
        client = WatchedModelClient(
            SlowClient(0.0, until=finished), diagnoser=judge
        )
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_WATCHDOG_AFTER": "0.05",
                "FORGEL_WATCHDOG_INTERVAL": "0.05",
            },
        ):
            answer = client.complete([ModelMessage("user", "hello")])
        self.assertEqual(answer, "answer")
        self.assertGreaterEqual(judge.calls, 9)

    def test_the_step_gate_is_asked_before_every_call(self) -> None:
        events: list[str] = []

        def gate() -> None:
            events.append("gate")

        inner = SlowClient(0.0, answer="delegated")
        client = WatchedModelClient(
            inner, diagnoser=FakeJudge([]), gate=gate
        )
        self.assertEqual(
            client.complete([ModelMessage("user", "hi")]), "delegated"
        )
        client.set_gate(None)
        client.complete([ModelMessage("user", "hi")])
        self.assertEqual(events, ["gate"])


class DiagnoserTest(unittest.TestCase):
    def test_the_judge_returns_the_last_verdict_it_was_given(self) -> None:
        class Client:
            supports_tools = False

            def __init__(self) -> None:
                self.messages = []

            def complete(self, messages, model=None):
                self.messages = list(messages)
                return (
                    "some words\n"
                    + json.dumps(
                        {"verdict": "hung", "reason": "the process is idle"}
                    )
                )

        client = Client()
        judge = Diagnoser(client)
        verdict = judge(
            CallContext(kind="command", caller="test", detail="sleep"),
            {"elapsed_seconds": 600, "pid": 1},
        )
        self.assertIsNotNone(verdict)
        self.assertTrue(verdict.hung)
        self.assertEqual(verdict.reason, "the process is idle")
        self.assertEqual(client.messages[0].role, "system")
        self.assertIn("liveness judge", client.messages[0].content)
        self.assertIn("sleep", client.messages[1].content)
        self.assertIn("elapsed_seconds", client.messages[1].content)

    def test_an_answer_without_a_verdict_is_not_a_verdict(self) -> None:
        answers = [
            "",
            "I cannot decide.",
            '{"verdict": "maybe", "reason": "unclear"}',
            '{"reason": "missing verdict"}',
            "<tool_call>not json</tool_call>",
        ]

        for text in answers:

            class Client:
                supports_tools = False

                def complete(self, messages, model=None):
                    return text

            judge = Diagnoser(Client())
            outcome = judge(
                CallContext(kind="command", caller="t", detail="d"), {}
            )
            self.assertIsInstance(
                outcome, watchdog.UnusableVerdict, text
            )

    def test_a_judge_call_that_fails_returns_no_answer(self) -> None:
        class Client:
            supports_tools = False

            def complete(self, messages, model=None):
                raise RuntimeError("the judge endpoint is down")

        judge = Diagnoser(Client())
        self.assertIsNone(
            judge(CallContext(kind="command", caller="t", detail="d"), {})
        )

    def test_no_client_means_no_verdict(self) -> None:
        judge = Diagnoser(None)
        self.assertIsNone(
            judge(CallContext(kind="command", caller="t", detail="d"), {})
        )

    def test_the_judge_client_is_bounded_by_the_interval(self) -> None:
        from forgel.model import ModelConfig, OpenAICompatibleClient

        inner = OpenAICompatibleClient(
            ModelConfig(base_url="https://example.test/v1", api_key="k")
        )
        with mock.patch.dict(
            os.environ, {"FORGEL_WATCHDOG_INTERVAL": "0.2"}
        ):
            judge = watchdog.diagnoser_from(inner)
        assert judge is not None
        self.assertEqual(judge.client.config.timeout, 0.2)
        self.assertEqual(judge.client.config.total_timeout, 0.2)
        self.assertIsNot(judge.client, inner)


if __name__ == "__main__":
    unittest.main()

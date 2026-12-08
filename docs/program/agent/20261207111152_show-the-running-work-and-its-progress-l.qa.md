# Task QA: Show the running work and its progress live in the client

- Task: `20261207111152_show-the-running-work-and-its-progress-l`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **FAIL**
- Failure kind: `check`
- Exit code: 1
- Finished: 2026-12-08T21:48:01+00:00

## Checks

- environment test: fail (exit 1) [environment project @ /Users/okalistratov/Documents/sites/metaharness]
- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- repository test: pass (exit 0) [repo code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest discover -s tests
# cwd: /Users/okalistratov/Documents/sites/metaharness
......................................................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp_oiw376x/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp_oiw376x/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-b710ffe4: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
...............................................................E......................................................................................................................................[agent] 20261208213152_inspect-and-finish: context handoff to session 2 (~8933/3072 tokens)
[agent] 20261208213212_record-the-handoff: context handoff to session 2 (~5171/3072 tokens)
[agent] 20261208213212_record-the-handoff: context handoff to session 3 (~9446/3072 tokens)
...................................................................................E......................................................................................................E...................................................................................................................................................................................................................................................error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpvqyxoir6/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpvqyxoir6/no-such-folder'
....error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpgsloktwo/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpgsloktwo/private'
.................................[spec] task 1/1: writing
[plan] proposals-36300287: 1 task(s) recorded and queued
....................................................................................................................................................................................................................................................................................E..................................................................................................................................................................................................
======================================================================
ERROR: test_a_progress_checkpoint_without_an_answer_fails_the_attempt (test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 999, in decide
    raw = client.complete(
        messages, model=project_model_name(layout.control)
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/model.py", line 995, in complete
    raise ModelError("scripted model client has no response left")
forgel.model.ModelError: scripted model client has no response left

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_coding_agent.py", line 484, in test_a_progress_checkpoint_without_an_answer_fails_the_attempt
    ).run(self.project, task, log=lambda _message: None)
      ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/coding_agent.py", line 1005, in run
    ) = self._converse(
        ~~~~~~~~~~~~~~^
        layout,
        ^^^^^^^
    ...<7 lines>...
        log,
        ^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/coding_agent.py", line 1964, in _converse
    decision = self._progress_checkpoint(
        layout,
    ...<11 lines>...
        log,
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/coding_agent.py", line 2597, in _progress_checkpoint
    return controller.decide(
           ~~~~~~~~~~~~~~~~~^
        self.settings,
        ^^^^^^^^^^^^^^
    ...<8 lines>...
        repo_id=repo_id,
        ^^^^^^^^^^^^^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 1010, in decide
    raise ModelUnavailable(
    ...<2 lines>...
    ) from exc
forgel.model.ModelUnavailable: the controlling model is unavailable after 3 transport attempts: scripted model client has no response left

======================================================================
ERROR: test_the_controller_stops_when_no_answer_can_be_obtained (test_daemon.DaemonTest.test_the_controller_stops_when_no_answer_can_be_obtained)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 999, in decide
    raw = client.complete(
        messages, model=project_model_name(layout.control)
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/model.py", line 995, in complete
    raise ModelError("scripted model client has no response left")
forgel.model.ModelError: scripted model client has no response left

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_daemon.py", line 465, in test_the_controller_stops_when_no_answer_can_be_obtained
    handle_failure(
    ~~~~~~~~~~~~~~^
        settings,
        ^^^^^^^^^
    ...<5 lines>...
        lambda _m: None,
        ^^^^^^^^^^^^^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 877, in handle_failure
    decision = controller.decide(
        settings,
    ...<29 lines>...
        log,
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 1010, in decide
    raise ModelUnavailable(
    ...<2 lines>...
    ) from exc
forgel.model.ModelUnavailable: the controlling model is unavailable after 3 transport attempts: scripted model client has no response left

======================================================================
ERROR: test_an_unavailable_dependency_blocks_the_task (test_free_text_spec.FreeTextSpecTest.test_an_unavailable_dependency_blocks_the_task)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 1372, in _run_task
    task = _ensure_formal_spec(
        settings,
    ...<5 lines>...
        log,
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 1055, in _ensure_formal_spec
    spec["external_dependencies"] = dependencies.investigate(
                                    ~~~~~~~~~~~~~~~~~~~~~~~~^
        layout, intent, spec, client, log
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/dependencies.py", line 260, in investigate
    result = _parse(raw, dependencies)
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/dependencies.py", line 166, in _parse
    raise DependencyBlocked(
    ...<2 lines>...
    )
forgel.dependencies.DependencyBlocked: external dependencies have no reliable documentation or source and cannot be stubbed: weather

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 999, in decide
    raw = client.complete(
        messages, model=project_model_name(layout.control)
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/model.py", line 995, in complete
    raise ModelError("scripted model client has no response left")
forgel.model.ModelError: scripted model client has no response left

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_free_text_spec.py", line 186, in test_an_unavailable_dependency_blocks_the_task
    run_daemon(
    ~~~~~~~~~~^
        self.settings,
        ^^^^^^^^^^^^^^
    ...<3 lines>...
        client=client,
        ^^^^^^^^^^^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 1854, in run_daemon
    processed = run_once(settings, ledger, log, client)
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 1624, in run_once
    if _run_task(
       ~~~~~~~~~^
        settings, ledger, project, layout, task, client, log
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ):
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 1397, in _run_task
    handle_failure(
    ~~~~~~~~~~~~~~^
        settings, ledger, project, layout, task_id, model, log
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 877, in handle_failure
    decision = controller.decide(
        settings,
    ...<29 lines>...
        log,
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 1010, in decide
    raise ModelUnavailable(
    ...<2 lines>...
    ) from exc
forgel.model.ModelUnavailable: the controlling model is unavailable after 3 transport attempts: scripted model client has no response left

======================================================================
ERROR: test_a_stopped_plan_blocks_its_remaining_tasks (test_task_review.TaskReviewTest.test_a_stopped_plan_blocks_its_remaining_tasks)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 999, in decide
    raw = client.complete(
        messages, model=project_model_name(layout.control)
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/model.py", line 995, in complete
    raise ModelError("scripted model client has no response left")
forgel.model.ModelError: scripted model client has no response left

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/metaharness/tests/test_task_review.py", line 992, in test_a_stopped_plan_blocks_its_remaining_tasks
    run_once(
    ~~~~~~~~^
        replace(self.settings, plan_on_failure="stop"),
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<2 lines>...
        client=ScriptedModelClient(responses),
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 1624, in run_once
    if _run_task(
       ~~~~~~~~~^
        settings, ledger, project, layout, task, client, log
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ):
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 1515, in _run_task
    handle_failure(
    ~~~~~~~~~~~~~~^
        settings, ledger, project, layout, task_id, model, log
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/daemon.py", line 877, in handle_failure
    decision = controller.decide(
        settings,
    ...<29 lines>...
        log,
    )
  File "/Users/okalistratov/Documents/sites/metaharness/src/forgel/controller.py", line 1010, in decide
    raise ModelUnavailable(
    ...<2 lines>...
    ) from exc
forgel.model.ModelUnavailable: the controlling model is unavailable after 3 transport attempts: scripted model client has no response left

----------------------------------------------------------------------
Ran 1236 tests in 506.778s

FAILED (errors=4)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[
... [truncated, 28511 chars]
```

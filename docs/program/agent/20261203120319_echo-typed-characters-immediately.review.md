# Task Review: Echo typed characters immediately

- Task: `20261203120319_echo-typed-characters-immediately`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-03T18:29:41+00:00

## Summary

The attributed change removes the client's periodic background state refresh (the 0.5 s idle loop) and keeps a single state read beside the input at session open, plus one read after each owner request, so the key path no longer carries engine work and an idle session neither calls the engine nor writes to the screen. The echo, editing, ordering, idle-quiet, half-written input, slow/failing engine and pre-existing capability behaviours are covered by the attributed checks (tests/test_prompt_echo.py, tests/test_idle_session.py, tests/test_interactive.py, tests/test_redraw_scope.py, tests/test_retained_text.py), the repository test command and the environment checks all pass, and the README wording matches the behaviour the code now has. The seven detected test removals are renames/rescopes whose replacements are present in the same attributed change (tests/test_idle_refresh.py becomes tests/test_idle_session.py, and the idle-failure retained-text checks become state-read retained-text checks), so no scenario lost coverage; the developer justification named only the idle-refresh file, but the replacement tests for the retained-text renames are visible in the committed diff.

## Requirements

- FR-1/AC-1: a typed character appears at the keystroke with no perceptible delay.: pass — The only client work that stood between a keypress and the screen — the 0.5 s periodic state refresh and its repaint — is gone (IDLE_REFRESH_SECONDS, refresh_loop, idle_refresh removed); dispatch paints the character synchronously and tests/test_prompt_echo.py asserts the character's presence on screen inside the keystroke for a whole sentence.
- FR-2/AC-2: characters typed while an answer is outstanding are echoed at once and the submitted sentence is complete and in order.: pass — The answer runs on the worker thread while the input loop keeps taking keys; the tests type into the session while a real child-process engine stream is answering and assert both the echo and the exact submitted text.
- FR-3: characters typed in quick succession keep their order and are neither dropped nor duplicated.: pass — Covered by the repeated-character sequence check in tests/test_prompt_echo.py asserting the composer text and the drawn line.
- FR-4/AC-3: caret movement, deletion, history recall and pasting change the visible input immediately.: pass — These keys go through the same synchronous dispatch/paint path; the attributed check exercises left-caret, backspace, paste and up-arrow history recall and asserts the redrawn line each time.
- FR-5/AC-4: an idle session performs no engine work and produces no output of its own.: pass — The periodic reader and its stop/wanted events are deleted; the only state reads left are the opening read beside the input and the read after a request. tests/test_idle_session.py drives a silent input with a logging stub engine and asserts no engine invocation and no new output over the idle period.
- FR-6/AC-5: what the owner's own request produced is still shown, and a change made elsewhere appears with the next request.: pass — refresh() runs after the answer completes (show_state on success), and the idle path no longer picks up outside changes earlier; the idle-session test changes the stub state while silent, asserts nothing is shown, then asserts it appears with the owner's request. Judged by review alongside the automatic check.
- FR-7/AC-6: a half-written sentence survives an arriving answer or notice, with its caret, and can be submitted unchanged.: pass — The composer is not reset by state painting; the attributed idle-session and echo checks keep text and caret across an arriving answer and then submit exactly that text.
- FR-8/AC-7: a slow, failing or interrupted engine neither delays nor loses typed characters, states the failure and leaves the session usable.: pass — The key path never touches the engine, so answer time cannot reach it; state_lines now states a failure once per distinct masked message for the reads the owner caused (previously the post-request read was silent) and the retained-text and idle-session checks cover the failing engine and the continued usability.
- FR-9/AC-8: multi-line entry, large pastes, history, continuing a conversation, answers and tool activity, and non-interactive invocation still behave as before.: pass — The editor, transcript, streaming and LogPainter paths are untouched; only the idle reader was replaced, and invocation outside a TTY still joins the opening read with the same bounded wait as before.
- FR-10: invoking the client outside an interactive session keeps its behaviour and speed.: pass — The non-TTY branch still paints once, writes the prompt to the log and hands the opening read to a background thread joined with the same 2 s bound that the removed stop_refreshing used.
- A9: no offered capability dropped, checks whose premise was the withdrawn idle behaviour replaced by checks of the new behaviour, and no other check removed or weakened.: pass — tests/test_idle_refresh.py is renamed to tests/test_idle_session.py and rewritten to assert the new quiet-idle premise (opening state shown, nothing read or written while idle, outside change arrives with the next request, half-written text survives, failure stated on request, immediate end of input still clean); the three retained-text idle-failure checks are renames to the state-read equivalents and the replacement assertions (masked state_failure, forced vs unforced read) are present in the committed tests/test_retained_text.py.
- Documentation accuracy (README) for the new interactive behaviour.: pass — The README now states per-keystroke echo, that the written line is not taken away, that state is read at open and after each request, and that an idle session asks the engine for nothing; it names no timing or internal structure, so it states behaviour without a stale or volatile detail.

## Blocking

- none

## Test Removals

- line:def test_changes_while_the_owner_waits_show_without_a_sentence(self) -> None:
- line:def test_an_unchanged_state_is_not_repeated_while_the_owner_waits(self) -> None:
- line:def test_an_engine_failure_while_idle_keeps_the_session_usable(self) -> None:
- line:def test_task_and_release_state_refresh_without_being_asked(self) -> None:
- line:def test_a_settled_screen_is_not_written_again_while_the_owner_waits(self) -> None:
- line:def test_the_retained_idle_failure_hides_the_credential(self) -> None:
- line:def test_a_forced_refresh_retains_the_masked_state(self) -> None:
- line:def test_the_idle_failure_is_masked_before_it_is_retained(self) -> None:

- tests/test_idle_refresh.py: replaced -> tests/test_idle_session.py carries every scenario to the behaviour that replaced the idle refresh: the opening state is still shown, an idle session now asks the engine for nothing and writes nothing, a change made elsewhere appears with the next request, a half-written sentence survives and is sent whole, a failure is stated when the owner asks and the session goes on, and input that ends at once still prompts and ends cleanly.

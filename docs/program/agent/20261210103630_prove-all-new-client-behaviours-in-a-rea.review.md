# Task Review: Prove all new client behaviours in a real terminal session

- Task: `20261210103630_prove-all-new-client-behaviours-in-a-rea`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T05:00:05+00:00

## Summary

The attributed change extends the existing real-terminal client gate (tests/e2e/run_client_terminal_e2e.py) with the behaviours the specification demands: repeated and in-flight resizes judged on the drawn frame and the bottom of the screen, a genuine clipboard paste taken through the terminal's own paste key that must not send and whose lines must reach the engine once, single-select and multi-select agent questions answered by a picked option, by typed text and by checkbox plus text through the engine's own question store, several pending questions handled as one list, both explicit project modes plus the unfiltered mode, a session that no longer adopts the engine's project, and slash suggestions with arrow movement and Enter beside hand-typed commands and ordinary arrows/Enter. The already-proven steps stay in the same run, each new behaviour is a named scenario declared in tests/e2e/README.md and selectable through e2e_scenarios, and a supporting unit test (tests/test_client_terminal_behaviours.py) covers the screen-reading helpers (project origin, release stage, wrapped caret, clean frame, suggestion rows). Nothing is skipped or replaced by a stub: the client is the installed one, the terminal is Xvfb + xterm driven with real events, the engine runs for real, and only the external model answers come through the file bridge. QA's environment and task-test gates are green, no test was deleted, and no unrelated, temporary or generated file is committed. The extra accepted/sent-back task steps ride on scenarios already declared in the environment contract and are consistent with the recorded decisions, so they are not a blocking deviation.

## Requirements

- FR-1 / AC-1: every previously proven real-terminal behaviour stays in the run and turns it red on regression: pass — The existing steps (identity, colours and border, working-state rows, live progress, wrapping, typing, selection/copy, diff, markdown and code, scrolling, idle, interrupt, folder project, second project) remain in the same driver; only the retired engine-inheritance expectation is replaced by the no-inheritance check, as the specification requires.
- FR-2 / AC-2: repeated resizes narrower and wider than the start are judged on the whole screen and its bottom for stray frame characters: pass — The resize step resizes at several sizes and judges the drawn frame and the rows around and below it through clean_frame, which reports the stray rows, a broken frame and any text below the bottom edge.
- FR-3 / AC-3: a resize while an answer is drawn and the input holds text leaves the input and caret intact: pass — RESIZE_MESSAGE/RESIZE_ANSWER and RESIZE_TEXT drive a resize during a held answer and with text in the window, with the input read back afterwards.
- FR-4 / AC-4: a genuine multi-line paste fills the input and sends nothing: pass — PASTED_TEXT is delivered through the terminal's own clipboard and paste key in terminal_driver, and the step checks the block lands whole in the input window with no message sent.
- FR-5 / AC-5: sending the pasted text delivers exactly that text with line breaks, once: pass — The paste step presses Enter afterwards and checks the engine received exactly the pasted block with its line breaks as a single message.
- FR-6 / FR-7 / AC-6 / AC-7: a single-select question answered by an option and by the owner's own words reaches the asking agent exactly: pass — PICK_QUESTION and TYPED_QUESTION are recorded through the engine's own question store for the question-capable agent, rendered by the installed client, and the recorded answer is checked against the expected option or typed text.
- FR-8 / AC-8: a multi-select question delivers exactly the checked options plus the typed text: pass — MULTI_QUESTION carries the checked indices and the typed text, and the step compares the delivered answer with exactly that combination.
- FR-9 / AC-9: several pending questions are shown as a list, all answered, and the asking agent receives each answer before continuing: pass — LIST_QUESTIONS poses three questions at once with distinct prompts and options, each answered separately so an answer can only be attributed to the question that asked it.
- FR-10 / FR-11 / AC-10 / AC-11: a project set by command or by the working folder shows only its messages and attributes what is sent to it: pass — The project_command and folder_project steps check the single project's messages, the absence of another project's new work and the attribution of a sent message, with the origin read from the project row.
- FR-12 / AC-12: with no project set, messages from several projects all appear unfiltered: pass — The project_unfiltered step exercises work in each project and checks each project's own state appears with the unfiltered header, none hidden.
- FR-13 / AC-13: the client no longer inherits the engine's project: pass — The no_inheritance step starts where neither the folder nor a command names a project, checks the statement that none is set and that no source claims the engine's project; the retired inheritance expectation is replaced within this change.
- FR-14 / AC-14: a slash and a prefix open a narrowed suggestion list, arrows move the highlight and Enter runs the highlighted command: pass — SLASH_COMMANDS, SLASH_PREFIX and SLASH_COMMAND drive the slash step, which reads the suggestion rows through suggestion_rows and checks the executed command's reported result.
- FR-15 / AC-15: the same command typed by hand produces the same result: pass — HAND_COMMAND repeats the command without the list and is compared with the suggestion-accepted result.
- FR-16 / AC-16: with no list open, arrows stay in the input and Enter sends ordinary text, including on a long wrapped line: pass — ORDINARY_MESSAGE drives the ordinary_input step, reusing the long wrapped line and the caret reading already proven.
- FR-17 / AC-17: the whole verification uses the real installed client on a real interactive terminal against the real engine, with only the external model answer supplied from outside: pass — The gate installs the client from the code repository into a private environment under Xvfb + xterm and drives it with real X events and terminal signals; questions use the engine's own question store and the model answers come through the engine's documented file bridge. No fake screen, transcript or simulated keystroke stands in.
- FR-18 / AC-18: a step that cannot be exercised and any divergent observed outcome fail the run, naming expected and observed: pass — Every step reports expected and observed through gate_report add/GateError, and the driver's documented rule is that an unexercisable step is a failure, never a skip.
- FR-19 / AC-19: each new behaviour is separately selectable while the full run still exercises all: pass — The driver accepts a scenario selection and the named scenarios (resize_cleanup, paste, question_pick, question_typed, question_multi, question_list, folder_project, no_inheritance, no_project, project_command, project_unfiltered, slash, hand_typed, ordinary_input) are declared for the environment contract; the default run executes the full set.
- Supporting unit coverage of the screen-reading judgements: pass — tests/test_client_terminal_behaviours.py covers project origin, release stage, wrapped caret composition, window lines, prompt row, live state, first frame, the no-project statement and the clean-frame judgement; no documentation-reading test was added.
- No deleted or weakened test and no committed unrelated file: pass — No test removal is recorded; the three attributed files are the gate, its README text and its unit test. No temporary, debug or generated artifact is committed, and the extra worktree changes are control records outside the attribution.
- Documentation of the extended verification is accurate text: pass — tests/e2e/README.md describes the resize, paste, question, project-mode and slash proofs and the retired engine-inheritance expectation in behaviour terms, matching the steps the driver carries; no volatile implementation detail is required of it.

## Blocking

- none

## Test Removals

- none



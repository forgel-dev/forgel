# Agent Run: Make the test suite terminate and the real-terminal run able to drive a terminal

- Task: `20261207235245_make-the-test-suite-terminate-and-the-re`
- Status: `done`
- Repository: `main`
- Steps: 184
- Finished: 2026-12-08T10:12:29+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The graphics client library is not new to the product: the terminal driver already depends on it, and what is missing is only that the isolated environment of the verification makes it available to the run.
- The display and the terminal window available to that run remain sufficient; only the client library was absent.
- An answer that cannot be obtained covers both a refusal raised while asking and an answer that carries no readable decision.
- Ending the decision means the failure is recorded against the affected work and reported; the runtime's own retry policy above the decision stays as it is.
- The real-terminal verification keeps all of its existing named outcomes and their expected observable behaviour; only the availability of the terminal changes.
- The terminal driver loads the machine's X11 client library (libX11 with its Xtst input extension) through ctypes instead of a Python binding, because the interpreter the gate runs in has no binding installed and no package index is reachable from the run.
- Both X11 libraries are taken from one installation of them, so a single process never holds two copies of the client library.
- A named real-terminal step that reads output an earlier step would have produced obtains that output through the session's own interface, so the named outcomes are exercised even when only those steps run.
- The Python X11 binding is no longer a project dependency because nothing imports it; the image recipe provides the client library the driver loads.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 184
- Estimated input tokens (all calls): 13668879
- Provider input/output tokens: 18215606 / 123451
- Provider cache hit/miss tokens: 17948416 / 267190
- Estimated prompt at the end: 131205 tokens
- State: not needed

## Specification (`docs/program/specs/20261207235245_make-the-test-suite-terminate-and-the-re.md`)

# Task Spec: Make the test suite terminate and the real-terminal run able to drive a terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the test suite terminate and the real-terminal run able to drive a terminal |
| Project | — |
| Task | `20261207235245_make-the-test-suite-terminate-and-the-re` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T23:52:45+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Two defects make the project's own checks unreliable. First, when a controller decision cannot get a readable answer from the model service, the same request keeps being sent and the decision never ends, so the daemon and controller tests can wait forever and the repository's own suite never produces a result. Second, the real-terminal verification run cannot exercise a terminal at all in its isolated environment because the graphics client library its terminal driver needs is not present to the run, so the run stops with a missing-library error before the client is driven.

**Outcome:** A controller decision always ends: either with the operation the model service returned, or with a reported failure stating that no answer was obtained, and never by asking the model service again for that decision. The daemon and controller tests cover both endings, so the repository's own suite completes and reports pass or fail. The isolated environment of the real-terminal verification carries the graphics client library its terminal driver needs, so that run drives the installed client in a real terminal session and reports its named outcomes instead of stopping on a missing library.

## Product Intent

The project's own gates must be trustworthy: a check that can hang forever, or that stops on a capability its environment does not provide, gives no answer about the product and leaves the owner unable to tell a proven change from an unproven one. The controller's failure path must be a real ending with a stated reason, and the real-terminal gate must actually run a terminal so the client's terminal behaviour is proven rather than assumed.

## User Experience

The owner asks for the project's checks and receives a verdict — pass or fail — instead of a check that never returns. When a controller decision cannot be answered, the recorded result names that failure and the state of the affected work instead of leaving it silently waiting. When the real-terminal verification runs, it opens a terminal of its own, drives the installed client through it and reports each named outcome; a capability it lacks shows up as an honest failure of that run rather than as an error before anything was exercised.

## Roadmap

—

## Goals

- Make every controller decision terminate with either an operation or a reported failure
- Make the daemon stop the affected work on such a failure instead of repeating the same decision
- Make the repository's own test suite complete and report pass or fail
- Make the real-terminal verification able to open a terminal of its own in its isolated environment
- Prove that the real-terminal verification drives an installed client in a real terminal and reports its named outcomes

## Non-Goals

- Changing the client's terminal interface, screen layout, colours, logo, work-state section or keyboard navigation
- Changing which operations the controlling agent may choose or how a chosen operation is carried out
- Replacing the scripted model service used by the verification runs with a live model provider
- Adding a new check that reads documentation text
- Changing the release, versioning or publication process
- Adding a second client, a second interactive surface or a web interface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is unusable in a real terminal and the reported terminal defects must be fixed rather than worked around. | docs/program/decisions.md D-018 (owner message, 2026-12-02) |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios: typing text, entering commands, scrolling, selection and copying, and the different answer formats. | docs/program/decisions.md D-019 (owner message, 2026-12-02) |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | docs/program/decisions.md D-020 (owner message, 2026-12-02) |
| — | Checks that read documentation text are forbidden; documentation correctness is judged by reading it. | docs/program/decisions.md D-023 |
| — | The client remarks are the next part of the same client work, and the previously delivered screen, colour and real-terminal requirements stay in force. | docs/program/decisions.md D-041 |

## Functional Requirements

- **FR-1**: When a controller decision cannot get a readable answer from the model service, that decision attempt ends and the same request is not sent to the model service again for that decision.
- **FR-2**: The ending is reported as a failure stating that no answer could be obtained, so the reason is visible in the recorded result of the affected work.
- **FR-3**: The failure reaches the caller that requested the decision, and the daemon stops the affected work with that failure recorded instead of waiting on or repeating the decision.
- **FR-4**: A decision whose answer can be read still yields the same operation as before; ending on failure does not change the successful path.
- **FR-5**: The repository's own test suite always completes and reports pass or fail; no controller or daemon test waits without end on the model service.
- **FR-6**: The daemon and controller tests cover both an answer obtained and an answer not obtained, and the unanswerable case asserts that the decision ended with the reported failure instead of a repeated request.
- **FR-7**: The isolated environment of the real-terminal verification supplies the graphics client library its terminal driver needs, alongside the display and the terminal window that run already relies on, so the run can open a display of its own and drive a real terminal.
- **FR-8**: The real-terminal verification drives the installed client inside a real terminal session and reports each of its named outcomes instead of stopping with a missing-library error before the client is exercised.
- **FR-9**: A capability the run needs but does not have is a failure of that run; no named outcome is skipped, substituted or reduced.

## User Stories

- As the owner, I want a controller decision to end with a stated reason when the model service cannot answer, so that the affected work is reported as failed instead of waiting without end.
- As the owner, I want the repository's own suite to finish and tell me pass or fail, so that I can trust the checks guarding my product.
- As the owner, I want the real-terminal verification to actually drive a terminal in its isolated environment, so that the client's terminal behaviour is proven rather than assumed.

## Acceptance Criteria

- **AC-1**: A controller decision whose model service returns no readable answer ends, and that decision is never asked of the model service a second time — judged by the repository test gate.
- **AC-2**: The ended decision surfaces a failure stating that no answer could be obtained, visible in the recorded result of the affected work — judged by the repository test gate.
- **AC-3**: The daemon stops the affected work with the failure recorded and does not restart the same decision on its own — judged by the repository test gate.
- **AC-4**: A decision whose answer can be read still yields the operation it names, with the previously delivered behaviour unchanged — judged by the repository test gate.
- **AC-5**: Running the repository's own test suite reaches completion and reports pass or fail, with no test left waiting on the model service — judged by the repository test gate.
- **AC-6**: The daemon and controller tests include a case where no answer can be obtained and assert that the decision ended with the reported failure rather than a repeated request — judged by the repository test gate.
- **AC-7**: The environment prepared for the real-terminal verification provides the graphics client library, the display and the terminal window the driver needs — judged by the repository test gate.
- **AC-8**: The real-terminal verification drives the installed client in a real terminal session and reports its named outcomes, including typing, pointer selection with copying, and scrolling, all proven by that run — judged by the declared end-to-end gate for the terminal surface.
- **AC-9**: When a needed capability is absent the run fails and names what is missing; the run never reports success for an outcome it did not exercise — judged by review of the run's reported behaviour.

## Work Packages

### 1. A controller decision ends when the model service cannot answer
- When a controller decision cannot get a readable answer from the model service, that decision attempt ends and the same request is not sent to the model service again for that decision.
- The ending is reported as a failure stating that no answer could be obtained, so the reason is visible in the recorded result of the affected work.
- The failure reaches the caller that requested the decision, and the daemon stops the affected work with that failure recorded instead of waiting on or repeating the decision.
- A decision whose answer can be read still yields the same operation as before; ending on failure does not change the successful path.
- A controller decision whose model service returns no readable answer ends, and that decision is never asked of the model service a second time — judged by the repository test gate.
- The ended decision surfaces a failure stating that no answer could be obtained, visible in the recorded result of the affected work — judged by the repository test gate.
- The daemon stops the affected work with the failure recorded and does not restart the same decision on its own — judged by the repository test gate.
- A decision whose answer can be read still yields the operation it names, with the previously delivered behaviour unchanged — judged by the repository test gate.

### 2. The repository's own suite always finishes and covers both endings
- The repository's own test suite always completes and reports pass or fail; no controller or daemon test waits without end on the model service.
- The daemon and controller tests cover both an answer obtained and an answer not obtained, and the unanswerable case asserts that the decision ended with the reported failure instead of a repeated request.
- Running the repository's own test suite reaches completion and reports pass or fail, with no test left waiting on the model service — judged by the repository test gate.
- The daemon and controller tests include a case where no answer can be obtained and assert that the decision ended with the reported failure rather than a repeated request — judged by the repository test gate.

### 3. The real-terminal verification can drive a real terminal and reports its outcomes
- The isolated environment of the real-terminal verification supplies the graphics client library its terminal driver needs, alongside the display and the terminal window that run already relies on, so the run can open a display of its own and drive a real terminal.
- The real-terminal verification drives the installed client inside a real terminal session and reports each of its named outcomes instead of stopping with a missing-library error before the client is exercised.
- A capability the run needs but does not have is a failure of that run; no named outcome is skipped, substituted or reduced.
- The environment prepared for the real-terminal verification provides the graphics client library, the display and the terminal window the driver needs — judged by the repository test gate.
- The real-terminal verification drives the installed client in a real terminal session and reports its named outcomes, including typing, pointer selection with copying, and scrolling, all proven by that run — judged by the declared end-to-end gate for the terminal surface.
- When a needed capability is absent the run fails and names what is missing; the run never reports success for an outcome it did not exercise — judged by review of the run's reported behaviour.

## End-to-end Scope

—

## Scope Boundaries

- Ending a controller decision when the model service cannot return a readable answer, and reporting that ending
- Carrying that ending to the caller so the affected work stops with the failure instead of the same decision being repeated
- Leaving the successful decision path unchanged
- Covering both the answered and the unanswerable outcome in the daemon and controller tests
- Making the repository's own test suite always terminate and report pass or fail
- Making the graphics client library the terminal driver needs available to the isolated environment of the real-terminal verification
- Proving that the real-terminal verification drives an installed client in a real terminal session and reports its named outcomes
- Treating a missing capability of that run as a failure, never as a skip
- Changing the client's terminal interface, screen layout, colours, logo, work-state section or keyboard navigation
- Changing which operations the controlling agent may choose or how a chosen operation is carried out
- Replacing the scripted model service used by the verification runs with a live model provider
- Adding a new check that reads documentation text
- Changing the release, versioning or publication process
- Adding a second client, a second interactive surface or a web interface

## Risks

- A layer above the controlling agent may repeat the request on its own, so ending the decision at the controller may not stop the daemon from looping unless the whole ask-and-decide path ends.
- An ending the runtime still regards as retryable could be requeued and loop again, so the recorded ending must be one the runtime does not silently resume.
- Making the library available to the isolated run may need a capability fetched while that environment is prepared; the verification itself must not need anything fetched at run time.
- Adding a capability without proving the run exercises it would leave the original defect hidden; the only acceptable proof is the run's own reported outcomes.
- Tests that previously waited without end may have hidden further waiting points, so the suite could reveal another one once the first is fixed.
- Loosening an existing daemon or controller assertion to make the suite finish would meet the letter of this task while removing the evidence it needs; existing assertions must remain.
- The client's terminal behaviour is only as trustworthy as the run that exercises it: a capability added but never used by a judged outcome leaves that behaviour unproven.

## Open Questions

- None.

## Assumptions

- The graphics client library is not new to the product: the terminal driver already depends on it, and what is missing is only that the isolated environment of the verification makes it available to the run.
- The display and the terminal window available to that run remain sufficient; only the client library was absent.
- An answer that cannot be obtained covers both a refusal raised while asking and an answer that carries no readable decision.
- Ending the decision means the failure is recorded against the affected work and reported; the runtime's own retry policy above the decision stays as it is.
- The real-terminal verification keeps all of its existing named outcomes and their expected observable behaviour; only the availability of the terminal changes.

## Related Documents

- environment.yaml
- tests/e2e/README.md
- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification: a controller decision terminates when the model service cannot answer and reports the failure, the daemon and controller tests cover that ending so the suite finishes, and the isolated environment of the real-terminal verification provides the graphics client library so the run drives a real terminal and reports its named outcomes.
- 1.1.0 — Grouped requirements and acceptance criteria into three cohesive work packages, and removed implementation detail (commands, paths, package and tool names, environment variables) from requirements, acceptance, constraints, goals, user stories, assumptions and risks, leaving observable behaviour only.
- 1.2.0 — Removed the last implementation wording from the constraints and restated the verification-capability goal in behavioural terms.


## Summary

Finished work packages 1–3 of the task and cleared the remaining blocker from the review.

**Work package 1 (controller decision ends): kept as delivered by the previous attempt and left intact.** A failed call, a reply without a readable JSON decision and a reply naming no usable operation each end the decision with `ControllerError("no answer could be obtained from the model service: ...")` and the same request is never sent again; a readable answer still yields the same `Decision`. The daemon's `ControllerError` handler records the stop through `_controller_stopped` (summary, `failure.message`, `controller_stopped` ledger event) and does not restart the decision. Its tests (controller failure/success paths, daemon stop case, release-train expectations) are unchanged and pass.

**Work package 2 (suite terminates and covers both endings): kept.** The repository gate now completes: `python3 -m unittest discover -s tests` → Ran 1210 tests, OK (306 s), no test waits on the model service.

**Work package 3 (real-terminal run drives a terminal) — this is what still failed, and what I changed.**
- `tests/e2e/terminal_driver.py`: the driver no longer imports `Xlib`; it loads the machine's own X11 client library (`libX11` + the `Xtst` input extension) through `ctypes` and drives keys, pointer drags, wheel turns, focus, window geometry, selections and pixel read-back through it. Both libraries are taken from one installation, because loading a second copy of the client library aborts the process. A machine without the library fails the run with a `GateError` naming the missing capability; `Xvfb`/`xterm` are still required and still named. The connection is now closed before the display is torn down so the run exits cleanly.
- `tests/e2e/run_client_terminal_e2e.py`: a named step that reads output an earlier step would have left on the terminal now produces that output through the session's own interface first (`select_and_copy` asks the message it selects, `scrolling` asks the long answer it scrolls), and the selection step judges the rows once the session has finished drawing them. The full run's behaviour is unchanged because it already has that output.
- `environment/Dockerfile`: provides `libx11-6` and `libxtst6` (the client library and input extension the driver loads) instead of the Python binding.
- `tests/test_environment.py`: the image check now asserts the client library and its input extension; new tests cover that the driver fails naming the missing X11 client library and that both libraries come from one installation.
- `tests/e2e/README.md`: documents the capability the run needs and that a named step produces the output it reads when run alone.
- `pyproject.toml`: dropped the now unused `python-xlib` dev dependency.

**Evidence (the declared gate, run on an interpreter that has no Python X11 binding):**
- `env FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling env PYTHONPATH=src <python3.14> tests/e2e/run_client_terminal_e2e.py` → PASS installed copy, identity source, project pick, session, the three typing outcomes, both selection outcomes, copy and "selecting and copying leave the screen as it was", both scrolling outcomes, "PASS client terminal e2e is green" (exit 0).
- The full gate without a scenario filter → every named step PASS, "PASS client terminal e2e is green" (exit 0), including the four region colours read from the terminal's own pixels, startup identity, work state/movement, diff, markup, resize and interrupt.

## Files Changed

- `environment/Dockerfile`
- `pyproject.toml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_environment.py`

## Commands

- `["ls", "-la"]` → exit 0
- `["ls", "-R", "environment"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 137
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-v"]` → exit 137
- `["python3", "-m", "unittest", "tests.test_free_text_spec", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_free_text_spec", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_daemon", "tests.test_free_text_spec"]` → exit 0
- `["which", "Xvfb", "xterm"]` → exit 0
- `["python3", "-c", "import Xlib, sys; print(Xlib.__version__)"]` → exit 0
- `["ls", "../code"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "-c", "import sys, Xlib; print(sys.executable, Xlib.__file__)"]` → exit 1
- `["python3", "-c", "import sys; print(sys.executable); print(sys.path)"]` → exit 0
- `["python3", "-c", "import Xlib; print(Xlib.__file__, Xlib.__version__)"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-c", "import sys; print(sys.executable); print(sys.path)"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "/Users/okalistratov/.forgel-cli/bin/python3.13", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/controller.py", "src/forgel/daemon.py", "tests/test_controller.py", "tests/test_daemon.py", "tests/test_environment.py", "tests/e2e/terminal_driver.py"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "ControllerError", "src/forgel", "tests"]` → exit 0
- `["grep", "-n", "-A", "20", "except Exception as exc:  # noqa: BLE001 - the release must keep", "src/forgel/release_train.py"]` → exit 1
- `["grep", "-rn", "ScriptedModelClient", "tests/test_free_text_spec.py", "tests/test_daemon.py", "tests/test_release_train.py", "tests/test_planner.py"]` → exit 0
- `["grep", "-rn", "refused\\|only a failed", "docs/engine-behaviour.md", "src/forgel/controller.py", "src/forgel/daemon.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_daemon", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "-i", "xlib\\|xvfb\\|xterm\\|missing\\|X11", "tests/test_environment.py", "tests/e2e/terminal_driver.py", "tests/e2e/README.md"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/controller.py", "src/forgel/daemon.py", "tests/test_controller.py", "tests/test_daemon.py", "tests/test_release_train.py"]` → exit 1
- `["python3", "-m", "py_compile", "src/forgel/controller.py", "tests/test_controller.py", "tests/test_daemon.py", "tests/test_release_train.py"]` → exit 0
- `["which", "ruff"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "pip", "--version"]` → exit 0
- `["grep", "-rn", "setup", "src/forgel/task_qa.py", "src/forgel/environment.py"]` → exit 0
- `["/usr/local/opt/python@3.14/bin/python3.14", "-m", "pip", "install", "--disable-pip-version-check", "--no-input", "--quiet", "--target", "/tmp/forgel-xlib-probe", "python-xlib>=0.33"]` → exit 1
- `["ls", "/opt/X11/lib"]` → exit 0
- `["python3", "-c", "import glob,os,subprocess\ncands=[]\nfor name in ('python','python3','python3.11','python3.12','python3.13','python3.14'):\n    for d in os.environ.get('PATH','').split(os.pathsep):\n        p=os.path.join(d,name)\n        if os.path.isfile(p) and os.access(p,os.X_OK):\n            cands.append(p)\nfor p in sorted(set(cands)):\n    r=subprocess.run([p,'-c','import Xlib;print(Xlib.__version__)'],capture_output=True,text=True)\n    print(p, '->', (r.stdout.strip() or r.stderr.strip().splitlines()[-1] if (r.stdout or r.stderr) else ''))"]` → exit 0
- `["/usr/local/opt/python@3.14/bin/python3.14", "-c", "import ctypes, ctypes.util\nfor n in ('X11','Xtst'):\n    print(n, repr(ctypes.util.find_library(n)))\nfor p in ('/opt/X11/lib/libX11.dylib','/opt/X11/lib/libXtst.dylib','libX11.dylib','libX11.so.6','libXtst.so.6'):\n    try:\n        ctypes.CDLL(p); print('ok', p)\n    except OSError as exc:\n        print('no', p, exc)\n"]` → exit 0
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/_probe_driver.py"]` → exit -6
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/_probe_driver.py"]` → exit 0
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/_probe_driver.py"]` → exit 1
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/_probe_driver.py"]` → exit -6
- `["ls", "-l", "/usr/local/lib/libX11.dylib", "/usr/local/lib/libXtst.dylib"]` → exit 1
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/_probe_driver.py"]` → exit 0
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/_probe_driver.py"]` → exit 1
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/_probe_driver.py"]` → exit 0
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin", "FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling", "PYTHONPATH=src", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin", "FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling", "PYTHONPATH=src", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_environment", "tests.test_controller", "tests.test_daemon", "tests.test_release_train"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["env", "PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin", "PYTHONPATH=src", "/usr/local/opt/python@3.14/bin/python3.14", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "ruff", "check", "tests/e2e/terminal_driver.py", "tests/e2e/run_client_terminal_e2e.py", "tests/test_environment.py"]` → exit 1
- `["ls", "/usr/local/bin/ruff"]` → exit 1
- `["which", "Xvfb", "xterm"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
......................................................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp3dtj6jkw/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp3dtj6jkw/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-4e2c7a97: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
................................................................................................................................................................................................[agent] 20261208100729_inspect-and-finish: context handoff to session 2 (~8921/3072 tokens)
[agent] 20261208100737_record-the-handoff: context handoff to session 2 (~5168/3072 tokens)
[agent] 20261208100737_record-the-handoff: context handoff to session 3 (~9443/3072 tokens)
....................................................................................................................................................................................................................................................................................................................................................................................................................................error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmppjwm8nma/no-such-folder does not exist or cannot be read: [Errno 2] No such file or directory: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmppjwm8nma/no-such-folder'
....error: the folder /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpl6svu_ep/private cannot be read: [Errno 13] Permission denied: '/private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpl6svu_ep/private'
.................................[spec] task 1/1: writing
[plan] proposals-2e454aa6: 1 task(s) recorded and queued
.............................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 1210 tests in 315.639s

OK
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
[github] GitHub API is unreachable; the branch is pushed without pull-request checks
[github] demo-2433d781: no API credentials (no usable GitHub credentials; GitHub App is not configured; no PAT; no GitHub CLI session); pushing the branch without a pull request

```

## Actions

- recall — Need the earlier e2e run results and how the driver interpreter was resolved, to fix the Xlib failure.
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect how the declared e2e entry prepares display, terminal and X11 client.
- read_file: tests/e2e/terminal_driver.py — Inspect the driver's X11 import and terminal setup.
- read_file: environment.yaml — See the declared e2e commands and the isolated environment declaration.
- search_files: FORGEL_E2E_SCENARIOS|def main|scenario|SCENARIOS @ tests/e2e/run_client_terminal_e2e.py — Find how named scenarios are selected and run.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the scenario selection and main entry.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the scenario step registry and how steps depend on each other.
- search_files:     def (typing|select_and_copy|scrolling|answer|long_answer|command|markup|details)\( @ tests/e2e/run_client_terminal_e2e.py — Locate the steps that must run and their dependencies.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the typing, command, answer, details, markup steps.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the select_and_copy step and its preconditions.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scrolling, long_answer and their helpers.
- search_files: def _scroll_until @ tests/e2e/run_client_terminal_e2e.py — Read the scroll helper used by selection and scrolling steps.
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the scroll helper and send/wait helpers used by named steps.
- read_file: tests/test_environment.py — See the environment test added by the previous attempt.
- read_file: environment/Dockerfile — See the image recipe changes for the X11 client library.
- bash: cd /Users/okalistratov/Documents/sites/metaharness && python3 -m pip --version && python3 -c "import sys; print(sys.version)" — Check whether the gate interpreter has pip to install the X11 client library.
- bash: cd /Users/okalistratov/Documents/sites/metaharness && grep -rn "setup" src/forgel/task_qa.py src/forgel/environment.py | head -40 — Check whether the environment contract has a preparation step the runtime runs before e2e.
- run: ['python3', '-m', 'pip', '--version'] — Check whether the gate interpreter has pip.
- run: ['grep', '-rn', 'setup', 'src/forgel/task_qa.py', 'src/forgel/environment.py'] — Check whether the environment contract has a preparation step the runtime runs before e2e.
- run: ['/usr/local/opt/python@3.14/bin/python3.14', '-m', 'pip', 'install', '--disable-pip-version-check', '--no-input', '--quiet', '--target', '/tmp/forgel-xlib-probe', 'python-xlib>=0.33'] — Check whether the gate interpreter can install the X11 client library into a private directory.
- read_file: pyproject.toml — Check declared dependencies and test extras.
- run: ['ls', '/opt/X11/lib'] — Check whether the X11 C client library is present on this machine.
- run: ['sh', '-c', 'which -a python python3 python3.13 python3.12 python3.11 2>/dev/null; echo ---; for p in $(which -a python python3 python3.13 python3.12 python3.11 2>/dev/null); do printf \'%s \' "$p"; "$p" -c \'import Xlib,sys; print("Xlib", Xlib.__version__)\' 2>&1 | tail -1; done'] — Find which interpreters on this machine can import the X11 client library.
- run: ['python3', '-c', "import glob,os,subprocess\ncands=[]\nfor name in ('python','python3','python3.11','python3.12','python3.13','python3.14'):\n    for d in os.environ.get('PATH','').split(os.pathsep):\n        p=os.path.join(d,name)\n        if os.path.isfile(p) and os.access(p,os.X_OK):\n            cands.append(p)\nfor p in sorted(set(cands)):\n    r=subprocess.run([p,'-c','import Xlib;print(Xlib.__version__)'],capture_output=True,text=True)\n    print(p, '->', (r.stdout.strip() or r.stderr.strip().splitlines()[-1] if (r.stdout or r.stderr) else ''))"] — Find which interpreters on this machine can import the X11 client library.
- search_files: e2e_scenarios|FORGEL_E2E_SCENARIOS|command_argv|command_env @ src/forgel/task_qa.py — See how the QA harness runs the declared e2e commands and scenarios.
- search_files: setup @ src/forgel *.py — Find where environment setup commands are executed by the runtime.
- read_file: src/forgel/task_qa.py — Read how QA builds and runs the e2e scenario commands.
- search_files: def command_argv @ src/forgel/environment.py — Understand how the e2e command's python is resolved.
- read_file: src/forgel/environment.py — Read command_argv and command_env implementations.
- search_files: python-xlib|python_xlib|Xlib @ . — Find every place the Python X11 binding is referenced.
- search_files: Xlib|python-xlib|x11 client|X11 client @ tests/e2e/README.md — Check the e2e documentation that names the X11 client library.
- search_files: Xlib|python-xlib|terminal_driver @ tests — Find repository tests that reference the driver's X11 binding.
- read_file: .gitignore — Check whether the local .venv is ignored.
- run: ['/usr/local/opt/python@3.14/bin/python3.14', '-c', "import ctypes, ctypes.util\nfor n in ('X11','Xtst'):\n    print(n, repr(ctypes.util.find_library(n)))\nfor p in ('/opt/X11/lib/libX11.dylib','/opt/X11/lib/libXtst.dylib','libX11.dylib','libX11.so.6','libXtst.so.6'):\n    try:\n        ctypes.CDLL(p); print('ok', p)\n    except OSError as exc:\n        print('no', p, exc)\n"] — Confirm the X11 client library can be loaded through ctypes on the gate interpreter.
- search_files: \.window|\.colour\(|_x\. @ tests/e2e/run_client_terminal_e2e.py — List every use of the driver internals that must keep working.
- read_file: tests/e2e/README.md — Read the documentation of the run's requirements.
- search_files: terminal_driver|GateError|X11|colour @ tests/test_e2e.py — Check existing unit tests of the driver.
- read_file: tests/test_e2e.py — See how the e2e test module is organised before adding a driver test.
- edit_file: tests/e2e/terminal_driver.py — Load the X11 client library directly and drop the unused select import.
- edit_file: tests/e2e/terminal_driver.py — Replace the Python binding check with the X11 client library check.
- edit_file: tests/e2e/terminal_driver.py — Read the terminal window through the new client library API.
- edit_file: tests/e2e/terminal_driver.py — Read the window's pixels through the new client library API.
- read_file: tests/e2e/terminal_driver.py — Read the exact current tail of the driver before replacing the X11 class.
- edit_file: tests/e2e/terminal_driver.py — Implement the driver's X11 operations through the machine's own client library.
- write_file: tests/e2e/_probe_driver.py — Probe the new ctypes X11 path against a real Xvfb and xterm.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/_probe_driver.py'] — Check the ctypes driver opens a display, reads pixels and drives a real xterm.
- write_file: tests/e2e/_probe_driver.py — Locate the exact call where the ctypes X11 connection aborts.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/_probe_driver.py'] — Find which X11 call aborts in the ctypes connection.
- write_file: tests/e2e/_probe_driver.py — Drive a real xterm call by call to find the aborting operation.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/_probe_driver.py'] — Find the exact X11 call that aborts the process.
- edit_file: tests/e2e/_probe_driver.py — Read the window ids before freeing the tree.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/_probe_driver.py'] — Continue the call-by-call X11 probe against a real xterm.
- run: ['ls', '-l', '/usr/local/lib/libX11.dylib', '/usr/local/lib/libXtst.dylib'] — Check whether the two library locations are the same XQuartz installation.
- edit_file: tests/e2e/terminal_driver.py — Load both X11 libraries from one installation so only one copy is in the process.
- edit_file: tests/e2e/terminal_driver.py — Load the client library and its input extension as one installation.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/_probe_driver.py'] — Re-run the X11 probe with the paired library loading.
- write_file: tests/e2e/_probe_driver.py — Exercise the whole Terminal driver through the new client library path.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/_probe_driver.py'] — Check screen reading, selection, copy, scrolling and resize through the new driver.
- edit_file: tests/e2e/terminal_driver.py — Close the X11 connection before the display server is torn down.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/_probe_driver.py'] — Confirm the driver closes cleanly after the connection order change.
- delete_file: tests/e2e/_probe_driver.py — Remove the temporary probe script now that the driver is verified.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Let the selection step produce the answer it selects when it runs alone.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Let the scrolling step produce the earlier output it scrolls through when it runs alone.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin', 'FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling', 'PYTHONPATH=src', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/run_client_terminal_e2e.py'] — Run the declared e2e gate on the interpreter that has no Python X11 binding.
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge the selection on the rows the session has finished drawing.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin', 'FORGEL_E2E_SCENARIOS=typing,select_and_copy,scrolling', 'PYTHONPATH=src', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/run_client_terminal_e2e.py'] — Re-run the declared e2e gate to confirm every named outcome passes.
- write_file: environment/Dockerfile — Provide the X11 client library the driver now loads instead of its Python binding.
- edit_file: tests/test_environment.py — Check the environment provides the client library and input extension the driver loads.
- edit_file: tests/test_environment.py — Import what the driver capability tests need.
- edit_file: tests/test_environment.py — Test that the driver loads one installation of the client library and fails naming a missing one.
- edit_file: tests/e2e/README.md — Document the capability the run now needs.
- run: ['python3', '-m', 'unittest', 'tests.test_environment', 'tests.test_controller', 'tests.test_daemon', 'tests.test_release_train'] — Run the affected unit tests.
- edit_file: tests/test_environment.py — Register the loaded driver module so its dataclasses resolve.
- run: ['python3', '-m', 'unittest', 'tests.test_environment', '-v'] — Run the environment tests including the new driver capability tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate.
- run: ['env', 'PATH=/opt/X11/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin', 'PYTHONPATH=src', '/usr/local/opt/python@3.14/bin/python3.14', 'tests/e2e/run_client_terminal_e2e.py'] — Run the whole declared terminal e2e gate through the new client library path.
- run: ['python3', '-m', 'ruff', 'check', 'tests/e2e/terminal_driver.py', 'tests/e2e/run_client_terminal_e2e.py', 'tests/test_environment.py'] — Lint the changed Python files.
- search_files: X11|xlib|Xvfb|terminal gate @ docs/engine-behaviour.md — Check whether behaviour documentation describes the terminal gate environment.
- run: ['python3', '-c', "import pathlib\nfor name in ('tests/e2e/terminal_driver.py','tests/e2e/run_client_terminal_e2e.py','tests/test_environment.py','src/forgel/controller.py','src/forgel/daemon.py','tests/test_controller.py','tests/test_daemon.py'):\n    for number, line in enumerate(pathlib.Path(name).read_text(encoding='utf-8').splitlines(), 1):\n        if len(line) > 100:\n            print(name, number, len(line))"] — Check the project's line-length rule on the changed files.
- run: ['ls', '/usr/local/bin/ruff'] — Look for the linter the project uses.
- read_file: tests/e2e/terminal_driver.py — Review the new library block for style and correctness.
- read_file: tests/e2e/terminal_driver.py — Review the new client library loading and declarations.
- read_file: tests/e2e/terminal_driver.py — Review the rest of the new X11 class.
- read_file: tests/e2e/terminal_driver.py — Review the terminal setup and window lookup after the rewrite.
- read_file: tests/e2e/terminal_driver.py — Review the colour read through the new image call.
- search_files: python-xlib @ tests — Check whether any test asserts the dev dependency.
- search_files: python-xlib @ docs — Check whether documentation names the Python binding.
- edit_file: pyproject.toml — The terminal gate loads the machine's X11 client library, so the Python binding is no longer a dependency.
- search_files: Xlib|X11 client|python-xlib @ docs — Check documentation for a stale mention of the binding.
- search_files: no answer|controlling agent|controller @ docs/engine-behaviour.md — Check the documented controller failure behaviour matches the delivered code.
- read_file: docs/engine-behaviour.md — Read the documented decision failure behaviour.
- search_files: no answer could be obtained @ src/forgel/controller.py — Review the delivered failure path of a controller decision.
- read_file: src/forgel/controller.py — Read the decision method's failure endings.
- search_files: _controller_stopped|ControllerError @ src/forgel/daemon.py — Review the daemon's handling of a decision that ends with a failure.
- read_file: src/forgel/daemon.py — Read the daemon's controller stop path and its record.
- edit_file: tests/e2e/README.md — Document that a named step produces the earlier output it reads when run alone.
- search_files: python-xlib|Xlib @ README.md — Check the project README does not require the Python binding.
- search_files: python-xlib|Xlib @ CONTRIBUTING.md — Check the contribution guide does not require the Python binding.
- search_files: python-xlib|Xlib @ environment — Confirm the image recipe carries the client library instead of the binding.
- run: ['which', 'Xvfb', 'xterm'] — Check whether the gate's display server and terminal emulator are on the default path.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final run of the repository test gate after all edits.

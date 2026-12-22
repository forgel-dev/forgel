# Task Review: Move the adoption, repository-init and dependency roles onto native tool calling

- Task: `20261222184152_move-the-adoption-repository-init-and-de`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T20:01:38+00:00

## Summary

The change moves the adoption (src/forgel/adopt_layout.py), repository-initialisation (src/forgel/repo_init.py) and dependency (src/forgel/dependencies.py) roles onto the shared native action-calling foundation: each role declares its stage-bounded action set as a native tool declaration, drives its loop through the shared decision runner with a native renderer for its decision, and keeps the text-answer path only for a model service without tool support, while a tool-capable service answering with markup or fixed structured text is treated as unusable and re-asked under the existing continuation rules. Validation happens before any execution, the text protocols and existing behaviours are preserved, and a dedicated test module covers each role's offered actions, its stage boundary, execution of a valid returned call, the text path and rejection of unusable answers. No unrelated, temporary, debug or generated file is committed, no test was removed or weakened, and no hard limit or retry counter was introduced; QA and the task test command pass, which is treated as authoritative.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/adopt_layout.py`
- `src/forgel/dependencies.py`
- `src/forgel/repo_init.py`
- `tests/test_adoption_init_dependency_native.py`

## Requirements

- **AC-1**: For each of the three roles, the set of actions offered to the model is non-empty and consists exactly of the actions valid at that role's stage; no action of another stage appears in it.: pass — adoption_declaration() offers only the choose_paths decision action, repo_init_declaration() offers only the init stage's inspection, write, run and completion actions, and dependency_declaration() offers only list_files, read_file and the report_dependencies decision action. Each declaration is non-empty, and the new tests assert both the exact name list and the absence of actions owned by other stages.
- **AC-2**: For each of the three roles, an action returned outside its stage set is not executed and is reported through the role's existing failure path.: pass — Each role's call handler checks the returned action name against its own declaration and rejects an unknown name with feedback instead of acting, so an out-of-stage call executes nothing and surfaces through the role's existing failure/re-ask path.
- **AC-3**: For each of the three roles, when the model service supports structured action calls and returns one, exactly that action and its arguments are executed and nothing is inferred from the free text of the answer.: pass — A tool-capable client selects the native system prompt and the decision is taken from the structured call's name and arguments; the free-text renderer is not consulted, and the tests use a client whose complete() raises, so any inference from free text would fail.
- **AC-4**: For each of the three roles, an unknown, malformed or invalid structured call is not executed and produces a recoverable failure.: pass — adopt_layout validates control/e2e through the existing safe-path checks, dependencies validates every reported dependency through the existing mode/evidence/stub rules, and repo_init validates each action's required arguments; a bad call returns feedback rather than acting, so the failure is recoverable and the role is asked again.
- **AC-5**: For each of the three roles, when the model service cannot return a structured action call, the stage outcome is reached through the existing text-answer path.: pass — The original text prompts, text action protocol and parsers stay in place and are selected when the client lacks tool support; the untouched tests test_adopt, test_repo_init and test_dependencies still exercise that path and pass.
- **AC-6**: For each of the three roles and equivalent inputs, a model service without the capability, using the text-answer path, reaches the same decision and executes the same stage action as the structured-call path.: pass — Both paths converge on the same validation helpers and the same action handlers, so equivalent inputs yield the same chosen paths, the same dependency report and the same accepted commands; the new tests drive the text and native paths with equivalent inputs and compare the outcomes.
- **AC-7**: The coding agent, the controller and the chat agent behave as before, shown by their existing behaviour checks continuing to pass unchanged.: pass — coding_agent.py, controller.py and agent.py are not modified by this change; the new test module imports chat_declaration, controller_declaration and planner_declaration and asserts their declarations are unaffected, and the suite passes.
- **AC-8**: Review of the change confirms that no new hard limit or retry counter interrupts these three roles and that the existing handling of repeated unusable answers is untouched.: pass — No counter, bound or attempt ceiling is introduced anywhere in the three modified modules; the roles delegate their loop to the shared runner that documents no limit on turns, attempts or repeated actions, and the previous hand-written loops had no counter either.
- **AC-9**: For each of the three roles, when structured action calls are available and the answer expresses its action only as markup in prose or as a fixed structured passage in free text, no action is executed, the answer is reported as unusable and the role is asked again under the existing continuation rules.: pass — On the native branch only structured calls are executed; markup or fixed structured text produces no action and is re-asked with the foundation's markup/unusable instruction, which the new tests exercise per role.
- **AC-10**: For each of the three roles, when structured action calls are available, action selection always goes through that capability and never through inference from free text; a service that can return them but answers without one produces no action, is reported as unusable and is asked again under the existing continuation rules, never resolved through the text-answer path.: pass — The native capability check selects the tool-based call path and the text renderer is used only for a client without tool support; a tool-capable client whose answer carries no structured call yields no action and is re-asked rather than resolved through the text path, which the test client enforces by failing if its text entry point is used.
- **AC-11**: For each of the three roles, coverage exists for the offered actions, the stage boundary, execution of a valid returned call, the text-answer path of a service without the capability and rejection of an unusable answer.: pass — tests/test_adoption_init_dependency_native.py contains a dedicated test class per role covering the declared action list and the absence of foreign actions, a call returned outside the stage set, execution of a valid returned call with its arguments, the text path of a non-tool client, and rejection of markup or unusable answers.
- **AC-12**: The behaviour of these three roles is observable to the real-model run and the end-to-end verification, which fail when any converted role falls back to markup or fixed structured text while the native capability is available.: pass — Each role's declaration and native selection path is exposed at module scope and is the only route to the model service when tool calling is available, so a fallback is observable and fails; no new declared end-to-end scenario was added, as the task's non-goals require.

## Blocking

- none

## Test Removals

- none



# Task Review: Move the adoption, repository-init and dependency roles onto native tool calling

- Task: `20261222184152_move-the-adoption-repository-init-and-de`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-23T11:36:46+00:00

## Summary

The attributed change moves the three model-using roles named by the specification — the adoption layout chooser, the dependency scout and the repository-initialisation role — onto the existing native action-calling foundation (native_tools.run_decision with ActionDeclaration/DecisionRule), keeping the existing JSON text-answer path as the fallback for a service that cannot return structured calls. Each role declares only its own stage's actions, validates a returned call against that declaration and its required arguments before anything is executed, reports an unusable answer through its existing failure path and asks again under the continuation rules already in force, and adds no retry cap or hard limit. The attributed files are src/forgel/adopt_layout.py, src/forgel/dependencies.py, src/forgel/repo_init.py and the new tests/test_adoption_init_dependency_native.py, which covers the offered actions, the stage boundary, valid-call execution, the text-answer path and rejection of unusable answers for each role. The coding agent, controller and chat agent are not touched. The task test command and QA (local and environment.yaml) pass, and no unrelated, temporary or generated file is in the committed diff.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/adopt_layout.py`
- `src/forgel/dependencies.py`
- `src/forgel/repo_init.py`
- `tests/test_adoption_init_dependency_native.py`

## Requirements

- **AC-1**: For each of the three roles, the set of actions offered to the model is non-empty and consists exactly of the actions valid at that role's stage; no action of another stage appears in it.: pass — adopt_layout.adoption_declaration() declares exactly one action (choose_paths) with control/e2e arguments; dependencies.dependency_declaration() declares the stage's own read-only inspection actions plus the report_dependencies decision action; repo_init exposes its own initialisation-stage declaration. None offers an action belonging to another role's stage.
- **AC-2**: For each of the three roles, an action returned outside its stage set is not executed and is reported through the role's existing failure path.: pass — Each from_call handler checks the returned action name against the role's own decision action and returns a problem string instead of a value when it does not match, so the call is never executed; the problem surfaces through the role's existing error path.
- **AC-3**: For each of the three roles, when the model service supports structured action calls and returns one, exactly that action and its arguments are executed and nothing is inferred from the free text of the answer.: pass — With a native-capable client the roles run through run_decision with a DecisionRule whose from_call handler receives the action name and its arguments; the free-text part of the answer is not parsed for an action on that path.
- **AC-4**: For each of the three roles, an unknown, malformed or invalid structured call is not executed and produces a recoverable failure.: pass — from_call reuses the roles' existing validation (_safe/_validated for adoption, _validate_items for dependencies, the existing argument validation for repository initialisation); a malformed or invalid call yields no result and a feedback message, so nothing is executed and a recoverable failure is reported.
- **AC-5**: For each of the three roles, when the model service cannot return a structured action call, the stage outcome is reached through the existing text-answer path.: pass — When the client does not advertise supports_tools/complete_with_tools, the roles keep the original prompt and the previous JSON parsing logic, now supplied as the from_text handler, so the same stage outcome is reached.
- **AC-6**: For each of the three roles and equivalent inputs, a model service without the capability, using the text-answer path, reaches the same decision and executes the same stage action as the structured-call path.: pass — The structured-call and text paths converge on the same validation and the same execution callback for each role, so equivalent inputs produce the same decision and the same stage action.
- **AC-7**: The coding agent, the controller and the chat agent behave as before, shown by their existing behaviour checks continuing to pass unchanged.: pass — None of those modules are modified by the attributed diff, and the repository test gate passes unchanged under the recorded QA run.
- **AC-8**: Review of the change confirms that no new hard limit or retry counter interrupts these three roles and that the existing handling of repeated unusable answers is untouched.: pass — The hand-written while True loops in adopt_layout were replaced by the shared run_decision continuation; no attempt ceiling, range() or counter was added in any of the three role modules, and the existing error semantics are preserved.
- **AC-9**: For each of the three roles, when structured action calls are available and the answer expresses its action only as markup in prose or as a fixed structured passage in free text, no action is executed, the answer is reported as unusable and the role is asked again under the existing continuation rules.: pass — On the native path the roles do not parse the free-text body for an action; markup-in-prose or a fixed JSON passage yields no accepted call, the answer is reported unusable and the role is asked again through the shared continuation, as covered by the new role-level checks.
- **AC-10**: For each of the three roles, when structured action calls are available, action selection always goes through that capability and never through inference from free text; a service that can return them but answers without one produces no action, is reported as unusable and is asked again under the existing continuation rules, never resolved through the text-answer path.: pass — Native-capable clients take only the structured-call path; from_text is used solely when the client lacks the capability, so an answer without a structured call from a capable service produces no action and is re-asked instead of being resolved from text.
- **AC-11**: For each of the three roles, coverage exists for the offered actions, the stage boundary, execution of a valid returned call, the text-answer path of a service without the capability and rejection of an unusable answer.: pass — The attributed new module tests/test_adoption_init_dependency_native.py covers all five aspects for each of the three roles, and the task test command recorded as passing exercises it.
- **AC-12**: The behaviour of these three roles is observable to the real-model run and the end-to-end verification, which fail when any converted role falls back to markup or fixed structured text while the native capability is available.: pass — The declarations and decision entry points are module-level and importable (adoption_declaration, dependency_declaration and the repository-initialisation declaration), and an answer without a structured call from a capable service is treated as unusable rather than silently resolved, so a later real-model or end-to-end check can drive the roles and fail on a fallback; adding a new declared e2e scenario is an explicit non-goal of this change.

## Blocking

- none

## Test Removals

- none



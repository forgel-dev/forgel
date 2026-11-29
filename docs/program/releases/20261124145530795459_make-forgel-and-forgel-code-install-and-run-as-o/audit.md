# Release audit 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Round: 2
- Verdict: fail
- At: 2026-11-29T03:24:28+00:00

## Summary

The installation and version-compatibility work is delivered and its own repository checks pass, but the release is not clean as a whole: the main repository diff ships large product-code changes (daemon, coding agent, controller, release train, runtime model, model client) that no reviewed task specifies, accepts or covers, and the release's central one-command promise is verified only against a hand-written stand-in installer rather than the engine's actual installer. A shared, predictable temporary location used while fetching and executing the obtained installer is also a local security weakness. These are returned to the owning channels: unreviewed behaviours need covering tasks, and the acquisition temp location needs a fix.

## Findings

- [major] [process_defect] main: The main repository release diff ships large product-code changes that no reviewed task lists, specifies or covers. — Return these changes to work: the requirements writer should create task(s) that specify these behaviours in user-observable terms and have them implemented and reviewed, or the changes should be removed from the release.
- [major] [process_defect] code: The combined install and its cross-repository installer contract are verified only against a hand-written stand-in installer, not the engine's actual installer, and the task to add that check was cancelled. — Create a task that verifies the documented default installation against the engine's actual installer and version report in the engine repository.
- [minor] [code_defect] code: The remote acquisition downloads and executes the engine installer from a shared, predictable temporary location. — Make the temporary location private and unpredictable to the invoking user so no other user can place or replace the installer this run executes.

# Session State: Release audit: The release's central promise — one documented command installs and runs a worki

- Task: `20261128234052_release-audit-the-release-s-central-prom`
- Session: 1
- Status: in progress

## Goal

Continue the task in the repository. The repository on disk is the source of
truth; re-read files with read_file when needed.

## Requirements

- When the configured engine source is reached across the network, one default installation obtains the engine's installer from that source by fetching the engine source that source publishes, unpacking it and locating the engine installer within the unpacked tree, with no engine, no engine installer and no local copy of the engine source present beforehand, and with no option, flag or follow-up step from the user.
- The located installer is found wherever the published source places it within its unpacked tree, independently of the top-level directory name that source carries and of the working directory the run happens to use; a published source whose unpacked contents carry no engine installer is treated exactly as a source that supplies no installer.
- When the configured engine source cannot be reached, publishes nothing that can be read, or yields no engine installer, the run ends as a failure, installs and changes no engine, and reports that it cannot determine the engine version together with the required minimum engine version and the action the user can take.
- The run hands the obtained installer the engine's own published inputs describing the configured source and the installation targets and passes it no options of its own; the version the run treats as available is the one that installer reports when asked without installing anything, and the engine left in place is the one that installer writes when it is asked to install.
- A successful default installation leaves a runnable engine at or above the client's declared minimum that answers its own version report, and leaves the client using that engine with no further configuration, so the one documented line yields a working pair and running it again keeps an equal or newer engine instead of taking it backwards.
- The acquisition route of the default installation is verified for real: the published source is fetched across an actual network connection served from within the verification environment, the fetched source is unpacked, and the engine installer is located within that unpacked tree, so that a fault in fetching, unpacking or locating it changes the verification's result instead of passing; none of those steps is replaced by a substitute.
- The same verification covers a source whose top-level directory name differs from any name the run might expect, a source that carries no installer, and a source that cannot be reached, and each case produces the success or the failure this specification states rather than a silent pass.
- The same verification covers an installer whose own answers vary — the version it offers, a failure to report that version, and a failure to install — and shows that the run's decision and its installed, kept or replaced report follow those answers and that the installer received the engine's published inputs rather than options of the run's own.
- The user documentation describes the default installation as obtaining the engine's installer from the configured engine source across the network, states that nothing has to be installed beforehand, and states what the reader sees when that source cannot yield a supported engine.

## Acceptance Criteria

- With a source reached across the network that publishes an engine source whose top-level directory carries a name the run did not choose and whose tree contains the engine installer, a default run ends successfully, places the client, and leaves an engine at or above the declared minimum that answers its own version report.
- With a source reached across the network that publishes an engine source carrying no installer, a default run ends non-zero, reports that it cannot determine the engine version together with the required minimum engine version and the action available, and leaves no engine installed.
- With a source that cannot be reached, a default run ends non-zero with the same required content and leaves no engine installed.
- A default run against a source reached across the network leaves the engine version that the obtained installer reported as available and reports it as installed; with an engine already present at an equal or newer version no installation happens and the run reports it as kept.
- After a successful default run, the client's engine-backed behavior works against the engine that run placed, without an additional installation and without repeating the documented line.
- A fault deliberately introduced into fetching the published source, into unpacking the fetched source, or into locating the installer within it changes the verification's result to a failure instead of a pass.
- The verification exercises the differing top-level directory name, the source without an installer, the unreachable source, the installer's varying offered version, its failure to report a version and its failure to install, and each case yields the outcome this specification states.
- The verification fails when the obtained installer receives an option of the run's own instead of the engine's published inputs, or when the run's decision or its installed, kept or replaced report does not follow the installer's answers.
- Review of the user documentation finds the default installation described as obtaining the engine's installer from the configured source across the network, the absence of any prior installation stated, and the reader's outcome for a source that cannot yield a supported engine stated. Judged by review.

## Constraints

- none

## Assumptions

- none

## Files Changed

- install.sh

## Actions

- run: ['ls', '-la', 'tests'] — check whether the acquisition test module exists
- read_file: install.sh
- search_files: locate|ENGINE_FETCH_HELPER|obtain_engine|ENGINE_SOURCE_DIR|ENGINE_INSTALLER @ install.sh
- read_file: tests/stub_engine.py
- read_file: tests/stub_engine/install.sh
- read_file: install.sh
- read_file: tests/test_install.py
- search_files: FORGEL_ENGINE_SOURCE @ tests
- read_file: tests/test_install.py
- read_file: tests/test_install_engine.py
- search_files: version @ forgel_code/cli.py
- read_file: install.sh
- read_file: install.sh
- search_files: def locate @ install.sh
- edit_file: install.sh — define the locate helper the fetch program calls
- search_files: locate\(target\)|locate\(root\) @ install.sh
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_install_acquisition.py', '-v'] — run the new acquisition verification module

## Commands

- `['ls', '-la', 'tests']` -> exit 0
- `['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_install_acquisition.py', '-v']` -> exit 5

## Last Test Outcome

failed: python3 -m unittest discover -s tests -p test_install_acquisition.py -v (exit 5)

## Failing Check

python3 -m unittest discover -s tests -p test_install_acquisition.py -v

## Recent Observations

- edit_file: edited install.sh; sha256:82a68e0e2f45b3ee
- search_files: install.sh:212:def locate(root):
- run python3 -m unittest discover -s tests -p test_install_acquisition.py -v -> exit 5

## Next Step

Investigate the failing command `python3 -m unittest discover -s tests -p test_install_acquisition.py -v` and change the code or the approach; do not repeat it unchanged.

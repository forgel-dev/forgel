# Task Review: Build and pin libsqlite3 from sources in the Docker images with a build-time version check

- Task: `20261225151842_build-and-pin-libsqlite3-from-sources-in`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-25T15:24:11+00:00

## Summary

The change adds a single shared pin and accept-or-reject decision in `environment/sqlite_version.py` (pinned 3.55.0, minimum 3.51.3; 3.55.0 was confirmed on sqlite.org as a published release and the 2026 source archive URL resolves), a build-only stage in both `Dockerfile` and `environment/Dockerfile` that compiles that release via `environment/build_sqlite.sh`, and a produced-image stage that copies the compiled shared library over the base image's copy, refreshes the linker cache and then queries the image's own Python runtime (`sqlite3.sqlite_version`) and aborts the build through the checker, naming the found, pinned and required-minimum versions. The deploy build context in `src/forgel/deploy.py` now carries the two new build files so the root image still builds remotely, existing image capabilities and existing environment tests are untouched, and `tests/test_image_sqlite.py` exercises the accept/reject decision (below minimum, above minimum but not the pin, exact pin, pin below minimum, malformed version), the image definitions (one builder stage per image, no hardcoded release, install-then-verify ordering in the produced stage, no toolchain or source tree at runtime) and the deploy context. QA and the task test gate passed, no test was removed and no documentation-reading test was added; every acceptance criterion is met.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `Dockerfile`
- `environment/Dockerfile`
- `environment/build_sqlite.sh`
- `environment/sqlite_version.py`
- `src/forgel/deploy.py`
- `tests/test_image_sqlite.py`

## Requirements

- **AC-1**: Both produced images obtain their SQLite library by compiling the pinned source release during the image build and installing it into the image, so the library in force is the compiled pinned one and not the base image's — judged by the project test gate and by review of how the images are built.: pass — Both Dockerfiles add a build-only `sqlite-builder` stage that fetches and compiles the pinned sqlite-autoconf release through `environment/build_sqlite.sh`, and the produced stage copies `/opt/sqlite/lib/libsqlite3.so*` over the base image's library, runs `ldconfig`, removes `/opt/sqlite`, and then queries the runtime, so the compiled pinned library is the one in force; the test gate asserts the builder stage, the `COPY --from=sqlite-builder .../libsqlite3.so*`, `ldconfig` and the runtime version query in the produced stage.
- **AC-2**: The same pinned version at or above 3.51.3 is required for both images, and the project test gate fails when either image pins a version below 3.51.3 or when the two images pin different versions.: pass — The pin lives in one shared `environment/sqlite_version.py` that both image builds copy in; one test asserts `MINIMUM_VERSION == 3.51.3` and that the pin is at or above it, another asserts neither Dockerfile hardcodes a release and both take their pin from the shared file, so a too-low or divergent pin fails the gate.
- **AC-3**: A version below 3.51.3 is rejected, a version above 3.51.3 that differs from the pin is rejected, and the exact pinned version is accepted — judged by the project test gate exercising that decision with those values.: pass — `tests/test_image_sqlite.py` exercises `decision` and the CLI with versions below the minimum (3.51.2, 3.46.1, 3.40.1), a version above the minimum but not the pin (3.51.4) and pin+1, plus the exact pin, asserting the found, pinned and required-minimum values appear in the message and that the exact pin is accepted.
- **AC-4**: An image whose runtime would still load the base image's older SQLite library fails its own build, naming the version found, the pinned version and the required minimum, instead of being produced — judged by review of what the build verifies and at which point of the build it runs.: pass — The verification runs in the produced image stage after the library is installed and the linker cache refreshed, and it interrogates the runtime itself (`python3 -c 'import sqlite3; print(sqlite3.sqlite_version)'`) before calling the checker inside the same layer; a stale base-image library still loaded would report the old version and abort the build with the three values named. The image-definition test also asserts the check runs after the install and reads the runtime's version rather than source text.
- **AC-5**: The existing checks that assert the check environment's capabilities, including its display, terminal and input support, and the existing assertions about the project's environment pass unchanged — judged by the project test gate.: pass — No existing test file was modified; `tests/test_environment.py` still finds xvfb, xterm, libx11 and libxtst in `environment/Dockerfile` and still validates the environment contract, and the QA run against environment.yaml passed.
- **AC-6**: Neither produced image needs a compilation toolchain or SQLite sources at runtime, and the engine's behaviour outside the images is unchanged — judged by review and by the project test gate passing unchanged.: pass — The compiler, the downloaded archive and the extracted source exist only in the build-only stage, and the produced stage copies only the shared library and then deletes the build and check directories; the only engine-file change is adding the two new build files to the deploy image build context in `src/forgel/deploy.py`, which changes no runtime behaviour, and the task test gate passed.
- Scope and process constraints: one coherent change, every file the task needs, no unrelated, temporary, debug or generated file, no documentation-reading test, no e2e scenario added, changed or removed.: pass — All attributed files serve the task (two image definitions, the build script, the shared pin/decision module, the deploy build-context entries required by the new COPY instructions, and the new test); no documentation file was modified and no test reads documentation, and environment.yaml's declared e2e commands and scenarios are unchanged.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The returned pass matches the recorded evidence: the diff adds one shared pin at 3.55.0 (>= 3.51.3) read by both image definitions, a build-only stage compiling the pinned source, a produced-stage install plus runtime version query that aborts the build via the checker naming found/pinned/minimum, and tests exercising accept/reject and image structure; qa_status is pass, the task test command exited 0, no existing tests were modified, and the verdict states no blocking findings.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest tests.test_image_sqlite", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: Both produced images obtain their SQLite library by compiling the pinned source release during the image build and installing it into the image, so the library in force is the compiled pinned one and not the base image's — judged by the project test gate and by review of how the images are built.", "**AC-2**: The same pinned version at or above 3.51.3 is required for both images, and the project test gate fails when either image pins a version below 3.51.3 or when the two images pin different versions.", "**AC-3**: A version below 3.51.3 is rejected, a version above 3.51.3 that differs from the pin is rejected, and the exact pinned version is accepted — judged by the project test gate exercising that decision with those values.", "**AC-4**: An image whose runtime would still load the base image's older SQLite library fails its own build, naming the version found, the pinned version and the required minimum, instead of being produced — judged by review of what the build verifies and at which point of the build it runs.", "**AC-5**: The existing checks that assert the check environment's capabilities, including its display, terminal and input support, and the existing assertions about the project's environment pass unchanged — judged by the project test gate.", "**AC-6**: Neither produced image needs a compilation toolchain or SQLite sources at runtime, and the engine's behaviour outside the images is unchanged — judged by review and by the project test gate passing unchanged."], "qa_status": "pass"}

## Test Removals

- none



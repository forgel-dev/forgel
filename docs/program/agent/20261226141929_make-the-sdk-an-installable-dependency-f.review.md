# Task Review: Make the SDK an installable, dependency-free Python package

- Task: `20261226141929_make-the-sdk-an-installable-dependency-f`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-26T17:26:29+00:00

## Summary

The sdk repository is turned into a real installable, dependency-free package: an in-repository PEP 517 backend written with the standard library only (no build requirements in `[build-system]`), project metadata with a dynamic version read from a single declared `__version__` in the package, a stdlib-only PEP 440 normalization helper so the run-time reported version and the version the installer records agree even for an alpha spelling, a README documenting offline installation, the standard-library-only requirement and version reading, a refreshed repository summary in `FORGEL.md`, and a packaging test module proving offline installation into a fresh venv, import from outside the checkout, version agreement, absence of third-party requirements and independence from the engine. The attributed change contains only files the task needs, no temporary or generated files, no tests that read documentation text, and no weakened or removed tests; QA and the task test command pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `FORGEL.md`
- `README.md`
- `_build_backend.py`
- `pyproject.toml`
- `sdk/__init__.py`
- `tests/test_packaging.py`
- `sdk/_version.py`

## Requirements

- **AC-1**: A1 (package P1, check: repository test gate): Installation into a fresh environment that contains nothing but a standard Python installation succeeds from the repository's own sources, with no network access and with dependency resolution disabled.: pass — `tests/test_packaging.py` creates a fresh venv from the running interpreter and runs `pip install --no-index --no-deps <repo>` from a directory outside the checkout, with `PIP_NO_INDEX=1`, `PIP_CONFIG_FILE=/dev/null`, a clean HOME and proxies pointed at a dead port; `pyproject.toml` declares `build-backend = "_build_backend"` with `requires = []` and `backend-path = ["."]`, so no build requirement is fetched. The install succeeds.
- **AC-2**: A2 (package P1, check: repository test gate): The package declares no third-party runtime requirement, and the installed package imports and reports its version in an environment containing only the Python standard library.: pass — `dependencies = []` in `pyproject.toml`; the backend emits `Requires-Dist` lines only for declared dependencies (none) and the wheel METADATA is asserted to contain no `Requires-Dist:`. The installed package is imported in an isolated interpreter (`-I`) and `sdk.__version__` is read there; the distribution inventory of the fresh venv is asserted to contain only the SDK and the bootstrap tooling.
- **AC-3**: A3 (package P1, check: repository test gate): Producing and installing the package completes with nothing downloaded and with nothing beyond a standard Python installation required.: pass — `get_requires_for_build_wheel`/`get_requires_for_build_sdist` return `[]` (asserted by the build-backend tests); both the wheel and the sdist are produced by the stdlib-only backend in a `python -I` subprocess; the install stdout/stderr is asserted to contain no `downloading`, `looking in indexes`, `http://` or `https://`.
- **AC-4**: A4 (package P2, check: repository test gate): From a working directory outside the repository and without the repository sources present, the installed package imports under its single documented public name and reports its version.: pass — The README documents distribution name `sdk` and import name `sdk`; the test runs the import from a temporary outside directory with `-I` and asserts the resolved module file lives inside the venv, not under the checkout, and that the reported version equals the declared version.
- **AC-5**: A5 (package P2, check: repository test gate): The version reported at run time equals the version the installation records for the installed package, and both follow a single declared version value with no second copy that could diverge.: pass — `__version__` is declared once in `sdk/__init__.py`; `pyproject.toml` uses `dynamic = ["version"]` with no static version (asserted absent from `[project]`). The backend reads that single declaration and normalizes it through `sdk/_version.py`, and `sdk/__init__.py` exposes the same normalized value; the test asserts runtime version, `importlib.metadata.version("sdk")` and the recorded metadata `Version` are all identical.
- **AC-6**: A6 (package P2, check: repository test gate): Installing and importing the package succeeds in an environment where no other part of the product is present, and the package reaches neither the engine's internals nor its command surface.: pass — Install runs into a fresh venv built from the interpreter alone with nothing else present. The import proof patches `subprocess.Popen`/`subprocess.run` to raise, asserts no `forgel*` module is loaded into `sys.modules` and that no `forgel` executable is resolvable, and the package imports only stdlib modules.
- **AC-7**: A7 (package P3, check: repository test gate): The repository's proofs cover installation without network access, import after installation, version agreement and the absence of third-party runtime requirements, run with the Python standard library only, and are green.: pass — `tests/test_packaging.py` uses `unittest` and stdlib modules only and covers offline install, post-install import, version agreement, absence of third-party requirements, wheel RECORD hash/size integrity, dist-info metadata fields and sdist contents. QA and the declared task test command pass.
- **AC-8**: A8 (package P3, check: review): The repository's user-facing documentation is accepted by reading its text: it states the installation path that needs no package index, the standard-library-only runtime requirement and how to read the reported version, and it contains no volatile internal detail.: pass — Read by hand: README 'Requirements', 'Installation' and 'Public import name and version' state `python3 -m pip install --no-index --no-deps .`, that the standard library is the only runtime requirement, and version reading via `print(sdk.__version__)` plus `importlib.metadata.version("sdk")`. It mentions only stable facts (PEP 440 form, no package index, distribution and import name) and no build internals, timings, runtime bounds or local environment specifics.
- **AC-9**: A9 (package P3, check: review): The repository's proofs and stated checks verify product behaviour only; documentation claims are credited solely on the reviewer's reading of the text.: pass — No test reads documentation text; the README's mention in `tests/test_packaging.py` is only an sdist-archive membership assertion over a produced artifact (packaging behaviour), not a check of documentation claims. Documentation correctness rests on the reading recorded under AC-8.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict is consistent with the recorded evidence: QA passed, the task test command exited 0, and the attributed change (stdlib-only PEP 517 backend, dynamic version read from sdk/__init__.py, dependency-free metadata, README, stdlib-only packaging tests) satisfies every acceptance criterion with no unmet criterion or failed check.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest discover -s tests -t . -v", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: A1 (package P1, check: repository test gate): Installation into a fresh environment that contains nothing but a standard Python installation succeeds from the repository's own sources, with no network access and with dependency resolution disabled.", "**AC-2**: A2 (package P1, check: repository test gate): The package declares no third-party runtime requirement, and the installed package imports and reports its version in an environment containing only the Python standard library.", "**AC-3**: A3 (package P1, check: repository test gate): Producing and installing the package completes with nothing downloaded and with nothing beyond a standard Python installation required.", "**AC-4**: A4 (package P2, check: repository test gate): From a working directory outside the repository and without the repository sources present, the installed package imports under its single documented public name and reports its version.", "**AC-5**: A5 (package P2, check: repository test gate): The version reported at run time equals the version the installation records for the installed package, and both follow a single declared version value with no second copy that could diverge.", "**AC-6**: A6 (package P2, check: repository test gate): Installing and importing the package succeeds in an environment where no other part of the product is present, and the package reaches neither the engine's internals nor its command surface.", "**AC-7**: A7 (package P3, check: repository test gate): The repository's proofs cover installation without network access, import after installation, version agreement and the absence of third-party runtime requirements, run with the Python standard library only, and are green.", "**AC-8**: A8 (package P3, check: review): The repository's user-facing documentation is accepted by reading its text: it states the installation path that needs no package index, the standard-library-only runtime requirement and how to read the reported version, and it contains no volatile internal detail.", "**AC-9**: A9 (package P3, check: review): The repository's proofs and stated checks verify product behaviour only; documentation claims are credited solely on the reviewer's reading of the text."], "qa_status": "pass"}

## Test Removals

- none



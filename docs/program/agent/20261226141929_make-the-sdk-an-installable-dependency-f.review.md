# Task Review: Make the SDK an installable, dependency-free Python package

- Task: `20261226141929_make-the-sdk-an-installable-dependency-f`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-26T14:22:10+00:00

## Summary

The change turns the placeholder sdk repository into one installable, dependency-free Python package: a standard-library-only PEP 517 build backend declared with no build requirements, project metadata with a dynamic version read from the single declaration in the package, an importable `sdk` package exposing `__version__`, an offline/stdlib-only proof suite, and user-facing documentation. Installation into a fresh environment containing nothing but a Python installation, with no index and no dependency resolution, succeeds from the repository's own sources; the reported version and the installed/recorded version derive from one declared value; the package imports from outside the checkout and without the repository sources, with no engine present and no command invoked; the repository proofs use only the standard library, never read documentation text, and are green. The README states the index-free install path, the standard-library-only requirement and how to read the version, with no volatile internal detail. No blocking defect was found.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `FORGEL.md`
- `README.md`
- `_build_backend.py`
- `pyproject.toml`
- `sdk/__init__.py`
- `tests/test_packaging.py`

## Requirements

- **AC-1**: A1 (package P1, check: repository test gate): Installation into a fresh environment that contains nothing but a standard Python installation succeeds from the repository's own sources, with no network access and with dependency resolution disabled.: pass — The proof creates a fresh virtual environment from the standard interpreter and installs the repository checkout with `--no-index --no-deps`, with pip config, cache, user site and proxies disabled; the install exits zero.
- **AC-2**: A2 (package P1, check: repository test gate): The package declares no third-party runtime requirement, and the installed package imports and reports its version in an environment containing only the Python standard library.: pass — `dependencies = []` yields no `Requires-Dist`; the test runs `python -I` from an outside directory, asserts `Requires-Dist` is empty, and asserts the install environment holds only the sdk distribution plus base pip tooling.
- **AC-3**: A3 (package P1, check: repository test gate): Producing and installing the package completes with nothing downloaded and with nothing beyond a standard Python installation required.: pass — `requires = []` with an in-tree backend that imports only the standard library, `get_requires_for_build_wheel`/`_sdist` return empty lists, and the install output is asserted free of index, download and URL markers; the build runs in an isolated interpreter.
- **AC-4**: A4 (package P2, check: repository test gate): From a working directory outside the repository and without the repository sources present, the installed package imports under its single documented public name and reports its version.: pass — The proof runs from a temporary directory outside the checkout, asserts the imported module file lives under the temporary virtual environment and not under the repository root, and reports `__version__`.
- **AC-5**: A5 (package P2, check: repository test gate): The version reported at run time equals the version the installation records for the installed package, and both follow a single declared version value with no second copy that could diverge.: pass — `pyproject.toml` uses `dynamic = ["version"]` and the backend reads `__version__` from the package; the test asserts no static version in the project metadata and that `sdk.__version__`, `importlib.metadata.version` and the recorded `Version` are identical.
- **AC-6**: A6 (package P2, check: repository test gate): Installing and importing the package succeeds in an environment where no other part of the product is present, and the package reaches neither the engine's internals nor its command surface.: pass — The proof imports the package in a fresh virtual environment with `subprocess` patched to fail on any command invocation, and asserts no `forgel` module is loaded and no `forgel` executable exists.
- **AC-7**: A7 (package P3, check: repository test gate): The repository's proofs cover installation without network access, import after installation, version agreement and the absence of third-party runtime requirements, run with the Python standard library only, and are green.: pass — `tests/test_packaging.py` uses `unittest` and the standard library only and covers offline install, import after install, version agreement, environment inventory and wheel/sdist metadata and RECORD integrity; the declared task test command (`python3 -m unittest discover -s tests -t . -v`) passes.
- **AC-8**: A8 (package P3, check: review): The repository's user-facing documentation is accepted by reading its text: it states the installation path that needs no package index, the standard-library-only runtime requirement and how to read the reported version, and it contains no volatile internal detail.: pass — `README.md` gives `python3 -m pip install --no-index --no-deps .`, states the standard library is the only runtime requirement with nothing fetched, shows `sdk.__version__` and `importlib.metadata.version("sdk")`, and names no internal files, structure, timings or local environment specifics.
- **AC-9**: A9 (package P3, check: review): The repository's proofs and stated checks verify product behaviour only; documentation claims are credited solely on the reviewer's reading of the text.: pass — No test or guard reads a documentation file; the metadata assertions check version, `Requires-Dist` and `Requires-Python`, not prose. Documentation correctness was judged by reading `README.md` and `FORGEL.md`.
- Scope and repository rules: no unrelated, temporary, debug or generated files; no deleted or weakened existing test; no unrequested feature.: pass — The change contains only the build backend, project metadata, the `sdk` package, the packaging proofs, the README and the repository summary refresh in `FORGEL.md`; no CLI entry point, client capability, publication step or engine/client change; no test removals were detected and the worktree is clean with no escalations.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict is consistent with the recorded evidence: all nine acceptance criteria are supported by the changed sources (in-tree stdlib-only PEP 517 backend with empty build requires, dynamic version read from `sdk/__init__.py`, no declared dependencies, stdlib-only packaging tests, and README documenting the index-free install path, stdlib-only requirement and version reading), the QA status is pass, and the recorded test gate (`python3 -m unittest discover -s tests -t . -v`) exited 0 with no blocking findings.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest discover -s tests -t . -v", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: A1 (package P1, check: repository test gate): Installation into a fresh environment that contains nothing but a standard Python installation succeeds from the repository's own sources, with no network access and with dependency resolution disabled.", "**AC-2**: A2 (package P1, check: repository test gate): The package declares no third-party runtime requirement, and the installed package imports and reports its version in an environment containing only the Python standard library.", "**AC-3**: A3 (package P1, check: repository test gate): Producing and installing the package completes with nothing downloaded and with nothing beyond a standard Python installation required.", "**AC-4**: A4 (package P2, check: repository test gate): From a working directory outside the repository and without the repository sources present, the installed package imports under its single documented public name and reports its version.", "**AC-5**: A5 (package P2, check: repository test gate): The version reported at run time equals the version the installation records for the installed package, and both follow a single declared version value with no second copy that could diverge.", "**AC-6**: A6 (package P2, check: repository test gate): Installing and importing the package succeeds in an environment where no other part of the product is present, and the package reaches neither the engine's internals nor its command surface.", "**AC-7**: A7 (package P3, check: repository test gate): The repository's proofs cover installation without network access, import after installation, version agreement and the absence of third-party runtime requirements, run with the Python standard library only, and are green.", "**AC-8**: A8 (package P3, check: review): The repository's user-facing documentation is accepted by reading its text: it states the installation path that needs no package index, the standard-library-only runtime requirement and how to read the reported version, and it contains no volatile internal detail.", "**AC-9**: A9 (package P3, check: review): The repository's proofs and stated checks verify product behaviour only; documentation claims are credited solely on the reviewer's reading of the text."], "qa_status": "pass"}

## Test Removals

- none



# Compiles the pinned SQLite source release. The toolchain and the source tree
# stay in this build-only stage and never reach the produced image.
FROM python:3.12-slim AS sqlite-builder

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential ca-certificates curl \
    && rm -rf /var/lib/apt/lists/*

COPY sqlite_version.py build_sqlite.sh /opt/sqlite-build/
RUN sh /opt/sqlite-build/build_sqlite.sh \
    && sh /opt/sqlite-build/build_sqlite.sh old /opt/sqlite-old

FROM python:3.12-slim

# The test suite creates and inspects real git repositories, and the client
# terminal gate drives an installed client inside a real interactive terminal:
# a private X display, a terminal emulator, its fonts and the X11 client
# library its driver loads to press keys, drag the pointer and read the
# terminal's selections, with the input extension that delivers those events.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        git ca-certificates xvfb xterm xfonts-base libx11-6 libxtst6 \
    && rm -rf /var/lib/apt/lists/*

# Replaces the base image's SQLite library with the compiled pinned release and
# verifies, with the runtime of this produced image, the version it loads. The
# older library stays alongside it for the end-to-end refusal scenario and is
# never installed as the runtime's library: only a process that explicitly
# loads it uses it.
RUN mkdir -p /opt/forgel-e2e/sqlite-old/lib
COPY --from=sqlite-builder /opt/sqlite/lib/libsqlite3.so* /opt/sqlite/lib/
COPY --from=sqlite-builder /opt/sqlite-old/lib/libsqlite3.so* /opt/forgel-e2e/sqlite-old/lib/
COPY sqlite_version.py /opt/sqlite-check/sqlite_version.py
RUN set -eu; \
    target="$(python3 -c 'import os, sysconfig; m = sysconfig.get_config_var("MULTIARCH") or ""; d = os.path.join("/usr/lib", m) if m else ""; print(d if d and os.path.isdir(d) else "/usr/local/lib")')"; \
    rm -f "$target"/libsqlite3.so "$target"/libsqlite3.so.0 "$target"/libsqlite3.so.0.*; \
    cp -a /opt/sqlite/lib/libsqlite3.so* "$target"/; \
    ldconfig; \
    rm -rf /opt/sqlite; \
    found="$(python3 -c 'import sqlite3; print(sqlite3.sqlite_version)')"; \
    python3 /opt/sqlite-check/sqlite_version.py check "$found"; \
    old="$(LD_LIBRARY_PATH=/opt/forgel-e2e/sqlite-old/lib python3 -c 'import sqlite3; print(sqlite3.sqlite_version)')"; \
    python3 /opt/sqlite-check/sqlite_version.py old-check "$old"; \
    rm -rf /opt/sqlite-check

WORKDIR /workspace

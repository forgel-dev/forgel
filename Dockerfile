# Compiles the pinned SQLite source release. The toolchain and the source tree
# stay in this build-only stage and never reach the produced image.
FROM python:3.12-slim AS sqlite-builder

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential ca-certificates curl \
    && rm -rf /var/lib/apt/lists/*

COPY environment/sqlite_version.py environment/build_sqlite.sh /opt/sqlite-build/
RUN sh /opt/sqlite-build/build_sqlite.sh

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml README.md LICENSE ./
COPY src ./src
COPY registry ./registry
COPY jurisdiction ./jurisdiction

RUN pip install --no-cache-dir ".[github,tokens]" && \
    python -c "import tiktoken; tiktoken.get_encoding('cl100k_base')" || true

# The Docker CLI is used only by the per-project sandbox: it talks to a
# separate daemon over DOCKER_HOST. The host socket is never mounted.
ARG DOCKER_CLI_VERSION=27.5.1
RUN set -eux; \
    arch="$(dpkg --print-architecture)"; \
    case "$arch" in \
      amd64) cli_arch=x86_64 ;; \
      arm64) cli_arch=aarch64 ;; \
      *) echo "unsupported architecture: $arch" >&2; exit 1 ;; \
    esac; \
    apt-get update; \
    apt-get install -y --no-install-recommends \
      curl ca-certificates git openssh-client; \
    curl -fsSL "https://download.docker.com/linux/static/stable/${cli_arch}/docker-${DOCKER_CLI_VERSION}.tgz" \
      | tar -xz --strip-components=1 -C /usr/local/bin "docker/docker"; \
    rm -rf /var/lib/apt/lists/*

RUN groupadd --gid 10001 forgel && \
    useradd --uid 10001 --gid forgel --create-home \
    --shell /usr/sbin/nologin forgel

COPY deploy/entrypoint.sh /usr/local/bin/forgel-entrypoint
RUN chmod 0755 /usr/local/bin/forgel-entrypoint

# Replaces the base image's SQLite library with the compiled pinned release and
# verifies, with the runtime of this produced image, the version it loads.
COPY --from=sqlite-builder /opt/sqlite/lib/libsqlite3.so* /opt/sqlite/lib/
COPY environment/sqlite_version.py /opt/sqlite-check/sqlite_version.py
RUN set -eu; \
    target="$(python3 -c 'import os, sysconfig; m = sysconfig.get_config_var("MULTIARCH") or ""; d = os.path.join("/usr/lib", m) if m else ""; print(d if d and os.path.isdir(d) else "/usr/local/lib")')"; \
    rm -f "$target"/libsqlite3.so "$target"/libsqlite3.so.0 "$target"/libsqlite3.so.0.*; \
    cp -a /opt/sqlite/lib/libsqlite3.so* "$target"/; \
    ldconfig; \
    rm -rf /opt/sqlite; \
    found="$(python3 -c 'import sqlite3; print(sqlite3.sqlite_version)')"; \
    python3 /opt/sqlite-check/sqlite_version.py check "$found"; \
    rm -rf /opt/sqlite-check

ENV FORGEL_HOME=/data \
    FORGEL_REGISTRY=/app/registry/recipes.json \
    FORGEL_JURISDICTIONS=/app/jurisdiction \
    FORGEL_QA_RUNTIME=local \
    FORGEL_SANDBOX=local

VOLUME ["/data"]

# Starts as root only to chown the volume, then drops to UID 10001.
ENTRYPOINT ["forgel-entrypoint"]

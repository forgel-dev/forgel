#!/bin/sh
# Build the pinned SQLite source release and install it under /opt/sqlite.
#
# Runs in a build-only stage of both container images: the compiler, the
# downloaded archive and the source tree stay out of the produced image, which
# receives only the shared library.
set -eu

here="$(cd "$(dirname "$0")" && pwd)"
checker="$here/sqlite_version.py"

name="$(python3 "$checker" archive-name)"
url="$(python3 "$checker" archive-url)"

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

curl -fsSL "$url" -o "$work/$name"
tar -xzf "$work/$name" -C "$work"

cd "$work/${name%.tar.gz}"
./configure --prefix=/opt/sqlite --enable-shared --disable-static
make -j"$(nproc)"
make install

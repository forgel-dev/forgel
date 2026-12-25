#!/bin/sh
# Build the pinned SQLite source release and install it under /opt/sqlite.
#
# Runs in a build-only stage of both container images: the compiler, the
# downloaded archive and the source tree stay out of the produced image, which
# receives only the shared library.
set -eu

here="$(cd "$(dirname "$0")" && pwd)"
checker="$here/sqlite_version.py"

# ``pinned`` builds the compliant release for installation; ``old`` builds the
# release below the supported minimum into a separate prefix of the
# end-to-end stack, so the refusal path loads a genuinely older library.
variant="${1:-pinned}"
prefix="${2:-/opt/sqlite}"
case "$variant" in
  pinned)
    name="$(python3 "$checker" archive-name)"
    url="$(python3 "$checker" archive-url)"
    ;;
  old)
    name="$(python3 "$checker" old-archive-name)"
    url="$(python3 "$checker" old-archive-url)"
    ;;
  *)
    echo "unknown SQLite build variant: $variant" >&2
    exit 2
    ;;
esac

work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

curl -fsSL "$url" -o "$work/$name"
tar -xzf "$work/$name" -C "$work"

cd "$work/${name%.tar.gz}"
./configure --prefix="$prefix" --enable-shared --disable-static
make -j"$(nproc)"
make install

FROM python:3.12-slim

# The test suite creates and inspects real git repositories, and the client
# terminal gate drives an installed client inside a real interactive terminal:
# a private X display, a terminal emulator and its fonts.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        git ca-certificates xvfb xterm xfonts-base \
    && rm -rf /var/lib/apt/lists/*

# The terminal driver presses keys, drags the pointer and reads the terminal's
# selections through the X11 client library, so the gate's environment carries
# it: a gate that cannot open its display would fail before it drove anything.
RUN pip install --no-cache-dir "python-xlib>=0.33"

WORKDIR /workspace

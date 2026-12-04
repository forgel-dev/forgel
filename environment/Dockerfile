FROM python:3.12-slim

# The test suite creates and inspects real git repositories, and the client
# terminal gate drives an installed client inside a real interactive terminal:
# a private X display, a terminal emulator and its fonts. The X11 client
# library the gate uses is a Python package, declared with the test extras.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        git ca-certificates xvfb xterm xfonts-base \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

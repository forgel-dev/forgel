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

WORKDIR /workspace

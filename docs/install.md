# Installing Forgel for one user

Forgel has a one-command installer. It installs the engine for the invoking
user on Linux and macOS, without administrator rights, without a shared
location and without asking questions, so another installer can drive it
unattended. Before you start, satisfy its prerequisites: a Linux or macOS
machine, a checkout of this repository, and Python 3.11 or newer on `PATH`.
The installer uses that runtime to prepare the installation's own dependency
environment and obtains every runtime dependency itself, so no package,
environment or configuration step is needed before or after it. The command
below — run from the checkout root — is the complete install step.

```
sh install.sh
```

Progress, advice and failures go to standard error. Standard output carries
exactly one line on success: the installed engine version as a plain value.
Start a new terminal session and run `forgel version`; no start-up setting
needs to be edited by hand.

## Placing the engine and reaching it

The installer puts the engine under `FORGEL_INSTALL_ROOT` and its entry point
at `FORGEL_BIN_DIR` as the `forgel` command. It then makes that directory
reachable in newly started terminal sessions, and checks a newly started
session the way your start-up settings would: it waits for that session to
answer and states what the session resolved — the location of the engine, or
that the name was not found. When the name does not reach the installed engine
there — including when an older engine would be chosen first — the install ends
unsuccessfully, names the cause and the next action, and reports no version. A
session that never answers is a failed check, never a passing one.

The check only ever judges a session that reads the start-up setting the install
wrote: the installer starts the kind of session your terminal starts, and the
block it adds records which start-up file it belongs to. When the session does
not report that block, the install ends unsuccessfully without deciding whether
the engine is reachable, because that session cannot tell. The shell is the one
your session names, and when it names none, the shell that started the
installation and then your account's login shell. When the shell your terminal
runs has start-up settings the installer does not know, it says so and judges
nothing rather than writing a setting the shell never reads.

A session that was already running keeps the start-up settings it read before
the install. Start a new one. When the name is still missing there, run the
entry point by its full path — `~/.local/bin/forgel` by default, or the
`forgel` command in the command directory the installer named — and check that
your shell reads the start-up file the installer named; adding that directory
to `PATH` in the file your shell reads has the same effect.

## The installation's dependency environment

Every installation and update creates and owns a dedicated dependency
environment and places in it every runtime dependency the engine needs,
including its repository-hosting integration and its token and cost
accounting. The installer obtains those dependencies itself as part of the
same single action; you never prepare, activate or extend an environment and
never install a dependency by hand, and the action stays unattended and asks no
questions.

The installed engine and its daemon start only from the runtime and dependency
set of the environment created for that installation. They never use the
runtime that carried out the installation or anything installed elsewhere on
the machine, and they keep working after those outside runtimes or libraries
change or disappear. A client installed together with the engine shares the
same environment, so every installed entry point and launcher starts from that
one dependency set.

When the environment or one of its dependencies cannot be prepared, the run
ends unsuccessfully, names the failed step and the next action, reports no
version, and leaves a previously working installation working at its previous
version with nothing partially replaced.

## Confirming the installation

Ask the installed engine which version it is:

```
forgel version --json
```

The answer is exactly one JSON object on standard output, and its `version`
field is the installed engine version — the same value the install reported.
An internal pre-release (`X.Y.Z-alpha.N` and the other forms) is a comparable
version: it sorts below the final version with the same components, and alpha
sorts below beta, beta below rc.
Reading it needs no project, no model credential and no particular working
directory, and it writes nothing. A program consumes that object directly
instead of interpreting human-oriented text, so this report is the supported
way for another tool to judge engine compatibility. When the engine cannot
state a comparable version, the command ends unsuccessfully, names the cause
and reports no version, so a caller never reads a partial answer.

When the name `forgel` does not reach the entry point in the session at hand,
run `$FORGEL_BIN_DIR/forgel version --json`; the report is the same.

## Configuring the engine

A model key is the only required setting. The model address and the model name
have defaults and can be stored or supplied from outside like every other
setting, and all remaining settings are optional. The engine reports whether it
is configured and, when it is not, which minimal setting must still be set;
`forgel doctor` reports the same state and names the same missing setting. A
model key and endpoint pair that does not work is reported as a pair failure
naming both settings and the address in use, never showing the key value.

## Answering which version a target would install

```
sh install.sh --resolve
```

This mode answers one question and changes nothing: it installs nothing, edits
no start-up setting and leaves an installed engine at its version. Standard
output carries exactly one line, the version the same inputs would install, so
a caller can read and compare it. When the version cannot be determined — an
unreachable source, an unknown reference, or target information that carries no
version — the mode ends unsuccessfully, names the cause and the next action,
and reports no version at all.

## Removing the installation

```
sh install.sh --uninstall
```

Removal takes back exactly what the installer added: the installed engine
under `FORGEL_INSTALL_ROOT`, the `forgel` entry point in `FORGEL_BIN_DIR`, the
dependency environment the installation created, and the installer's
contribution to the user's terminal start-up settings. It leaves every other
line of that file as it was and keeps the user's own configuration and project
material under `~/.forgel`, which the engine's home holds. Afterwards `forgel`
is no longer reachable by name in a newly started terminal session. When
nothing was installed, removal succeeds and says that nothing was installed.

## Inputs

The installer reads its inputs from the environment and never prompts.

| Input | Default | Meaning |
|-------|---------|---------|
| `FORGEL_SOURCE` | the official distribution channel (PyPI) | the target source: the engine source tree directory, or a channel address |
| `FORGEL_REF` | the latest stable release | the target reference: a release version, or `latest` |
| `FORGEL_PYTHON` | a supported interpreter already on `PATH` | the runtime interpreter used to create the installation's dependency environment |
| `FORGEL_INSTALL_ROOT` | `~/.local/share/forgel` | the install location, owned by and reserved for the invoking user |
| `FORGEL_BIN_DIR` | `~/.local/bin` | the directory that holds the `forgel` command |

Both modes read the same inputs, so a caller can resolve a target and then
install that same target; the version the resolution mode reports is the
version that install then produces. An unknown or unsupported value ends
unsuccessfully with a message naming the cause and the next action.

The resolved version is what an already installed engine is compared against.
The comparison rule is strictly newer: only an available version that is
strictly newer than the installed one replaces it, and an equal or older
available version leaves the installed engine untouched. `sh install.sh`
installs the target it resolved, so a tool that keeps the engine current asks
for the available version first and installs only when the rule says to.

## Requirements

The engine needs Python 3.11 or newer. When no interpreter at or above that
version is present, the installer stops before changing anything, ends
unsuccessfully and names the required minimum and what to obtain. The
installer never installs an interpreter itself: a runtime already present on
the machine builds the installation's dependency environment, and after
installation the installed product starts only from the runtime and
dependencies of that environment.

The minimum supported SQLite library version is 3.51.3. The engine checks the
SQLite library version in use when it starts work and refuses to run on an
older one, naming the version found, the required minimum and the next action,
before any database is created, opened or modified and before the background
service starts. The installation health report shows the storage-library check
together with the version in use and fails on an older library with the same
message, without touching a database. On a machine below the minimum, install
or upgrade the SQLite library used by the engine's Python runtime to 3.51.3 or
newer and run the installation health report again.

Platforms other than Linux and macOS are reported as unsupported rather than
partially supported.

## The start-up contribution

The installer makes the engine reachable in newly started terminal sessions by
adding one delimited block to one start-up file of the invoking user. The file
is the one the shell your terminal runs reads first for the kind of session it
starts: for example a login shell reads the login start-up file, a plain
interactive one reads the shell's interactive start-up file. The block names
itself, the command that removes it and the start-up file it belongs to, so it
is identifiable without guesswork. Every other line of that file is preserved,
and repeated installs replace the block instead of adding another one.

After installing, the installer starts a terminal session the way the user's
start-up settings would and waits for it to answer what it reaches by name and
which of its start-up settings it read. Every run states that answer: the
location the session resolved for the engine, or that the name was not found.
When the engine is not reachable that way — including when an older engine
would be chosen first — the install ends unsuccessfully, names what the
installer changed, the block it added, where the engine was placed, what the
session resolved and the next action, and does not report a version. A session
that never answers fails the check instead of passing it. A session that did not
read the added block is never judged either way: the install ends unsuccessfully
and says that it cannot tell.

## Repeating and upgrading

Running the same installer again is the supported way to repair or upgrade an
installation. A run for the target that is already installed reports the same
version again and leaves one coherent installation working from its dependency
environment; a run for a newer target installs it, reports the newer version,
replaces the dependency environment with one matching that version and leaves
no older engine competing or selected. No prior removal is needed and no run
leaves a partially replaced installation: the chosen target and its dependency
environment are prepared and checked before anything live is replaced.

## Replacing a running daemon

When a daemon of this user's engine home is running at installation time, the
installation restarts that daemon on the newly installed version as part of the
installation and reports the restart. The restarted daemon runs from the
dependency environment created for the installed copy. The previous daemon
process no longer serves the engine afterwards, and only one daemon serves the
project.
Replacing the daemon needs no stop, start or reconfiguration by the owner.

Repeating an installation of the same version while a daemon runs restarts it
on that installed version and leaves one working daemon. An installation with
no daemon running starts none. Work that was in progress when the installation
ran continues on the restarted daemon, and recorded work and durable state are
kept without loss or duplication.

When the running daemon cannot be replaced, the installation ends
unsuccessfully with a message naming the daemon it could not replace, instead
of reporting success while the previous copy keeps serving.

## Failure safety

Every failure or interruption ends unsuccessfully with a message naming the
failed step and the next action the user can take, and leaves a previously
working installation working at its previous version. Nothing outside the
invoking user's own home and the chosen install location is changed.

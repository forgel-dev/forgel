# Agent Run: Reach a local daemon addressed by a local name without leaving the machine

- Task: `20261229193413_reach-a-local-daemon-addressed-by-a-loca`
- Status: `done`
- Repository: `sdk`
- Steps: 51
- Finished: 2026-12-30T00:02:24+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 51
- Estimated input tokens (all calls): 2592279
- Provider input/output tokens: 3285093 / 44749
- Provider cache hit/miss tokens: 3178240 / 106853
- Estimated prompt at the end: 55535 tokens
- State: not needed

## Specification (`docs/program/specs/20261229193413_reach-a-local-daemon-addressed-by-a-loca.md`)

# Task Spec: Reach a local daemon addressed by a local name without leaving the machine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Reach a local daemon addressed by a local name without leaving the machine |
| Project | — |
| Task | `20261229193413_reach-a-local-daemon-addressed-by-a-loca` |
| Plan | `` |
| Repository | `sdk` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-29T23:57:00+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The same-machine client library only accepts a daemon whose recorded local interface is a literal loopback address, so a daemon on the same machine recorded under a local name is treated as unusable local material and refused outright. A caller that connects to a daemon running right next to it cannot reach it when the daemon named itself by a local host name, although nothing about the connection needs to leave the machine.

**Outcome:** A client connecting to a daemon on the same machine recorded under a local name reaches that daemon on the local machine and the daemon answers, with the same automatic trusted same-machine access as for a loopback address and with every existing safeguard intact. While connecting to a same-machine daemon no connection attempt is ever made to an address that is not on the local machine; a recorded address or name that cannot be established as belonging only to this machine is refused before anything is contacted and the local credential never leaves the machine. The library's existing checks all pass with none skipped, disabled or removed, the new behaviour is covered against a real local listener, and the library's description of same-machine access states the behaviour as it now is.

## Product Intent

The client library is the thin way applications talk to the Forgel daemon API: same-machine access is automatic and trusted with nothing configured by the owner, and remote access is explicit with an address and a token. A daemon that identifies itself by a local name on the same machine must be as reachable as one that identifies itself by an address, and the trust boundary of same-machine access — only this operating-system user, only this machine — must never be crossed to make that work.

## User Experience

An application that uses the library to talk to the daemon on the same machine simply connects; the caller does not care whether the daemon recorded its interface as an address or as a local name and configures nothing either way. The connection succeeds, the daemon answers, and the caller gets the same same-machine connection it always got. If the recorded interface turns out not to be on this machine, or the name cannot be shown to belong only to this machine, the caller gets one clear refusal saying that the recorded address is not local to the machine and that the connection is refused, nothing is contacted, and the local credential is not disclosed.

## Roadmap

—

## Goals

- A same-machine daemon recorded under a local name is reachable through the library with the same automatic trusted access as one recorded under a loopback address.
- No connection attempt to an address outside the local machine is ever made while connecting to a same-machine daemon, and a record that cannot be shown to belong only to this machine is refused before anything is contacted.
- Every existing safeguard of same-machine access and every existing check stay in force, and the new behaviour is covered against a real local listener.
- The library's description of same-machine access tells the truth about the new behaviour.

## Non-Goals

- Changing the daemon or how it records its own interface and local credential.
- Changing the daemon API contract: its operations, its real-time event streams, its versioning or its error model.
- Changing remote access: it stays explicit with a protected address and an access token, with the peer verified before the token is sent.
- Making same-machine access depend on a token or connection setting configured by the caller, or offering an untrusted same-machine mode.
- Starting, stopping, restarting or reconfiguring a daemon from the library.
- Adding any runtime dependency, or changing how the library is packaged and installed.
- Depending on a separate client program or on components outside this library to prove the behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Same-machine access is automatic and trusted with no token configured by the owner, while remote access is explicit with an address and an access token; the daemon's own life cycle is never managed by clients through the API. | D-112, D-138 |
| — | Client operations go through the daemon API and the client library; the parameterised command surface is not the client's entry point. | D-118, D-127, D-139 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 (also D-143) |
| — | The client library is delivered in its own separate repository of the project and stays a thin client that does not depend on daemon internals. | D-113, D-124, D-137 |

## Functional Requirements

- **FR-1**: R1: When a same-machine daemon's recorded local interface is a host name that identifies this machine — a name that resolves only to addresses belonging to this machine, such as the machine's loopback name or the machine's own name — connecting completes against that daemon's local listener on the local machine and the daemon answers.
- **FR-2**: R2: A connection made through a local name keeps every safeguard of same-machine access unchanged: the local access material is used only when it is private to the current operating-system user; the listener is confirmed as the daemon of that engine home before the local credential is sent; a listener that is not that daemon, does not answer as one, or stays silent fails as a daemon that is unavailable without the credential being sent; the credential never appears in a failure message or in the textual representation of a connection; the wait for the daemon stays bounded; and the library never starts a daemon.
- **FR-3**: R3: The caller gets the same outcome for a local-name record as for a loopback address record: a same-machine connection that is not remote, names the daemon reached and the port it was reached on, reports that daemon's identity and protocol version, and stands ready for the same operations and event streams.
- **FR-4**: R4: While connecting to a same-machine daemon, no connection attempt is made to any address that is not on the local machine, whether the recorded interface is a name or an address: only addresses on the local machine are contacted; a recorded address that is not on the local machine, and a recorded name that resolves to any address outside the machine or cannot be established as resolving only to addresses on this machine, is refused before any connection attempt is made.
- **FR-5**: R5: A recorded interface that is not on the local machine is refused with the same kind of refusal the library already gives for unusable local access material — a refusal that also reports the daemon as unavailable and states that the recorded address is not local to the machine and that the connection is refused — no listener receives any request and the credential is not disclosed. A local name that resolves to an address on the local machine where nothing answers fails as a daemon that is unavailable within the bounded wait.
- **FR-6**: R6: The library's own checks exercise the new behaviour through the real library against a real listener on the local machine: connecting by a local name completes; a local name resolving to several local addresses where only one has a listener still completes; a name resolving outside the machine and an address outside the machine are both refused; and no connection attempt is recorded to an address outside the machine. The existing connection, remote-connection, streaming, operation, owner-conversation, work-event and packaging checks all pass with none skipped, disabled or deleted, and the one existing expectation that a local name is refused is replaced by the new expected behaviour for that case while refusal of non-local addresses stays checked.
- **FR-7**: R7: The library's description of same-machine access states the behaviour as it now is — a daemon interface recorded under a local name is reached on the same machine, and a recorded name or address that is not on the local machine is refused before anything is contacted — and no longer states that a recorded name is refused merely for not being a literal loopback address.

## User Stories

- As an application that uses the library, I want to connect to the daemon on the same machine even when the daemon recorded its interface under a local name, so that my client works without any configuration.
- As the owner, I want the library never to attempt a connection to a machine other than mine while connecting to my local daemon, so that same-machine access stays inside my machine.
- As a maintainer, I want the local-name behaviour covered against a real local listener with every existing check still green, so that this capability is neither refused again nor lost later.
- As a reader of the library's documentation, I want its description of same-machine access to match what the library does, so that I do not build a client on a false assumption.

## Acceptance Criteria

- **AC-1**: A1: Connecting to a local daemon whose recorded interface is a local name completes against the local listener, the daemon answers, and the caller receives the same same-machine connection outcome as for a loopback address record, naming the daemon reached and the port used.
- **AC-2**: A2: A local name that resolves to more than one address on the local machine, where only one of them has a listener, still reaches that listener and completes the connection, and the wait for the daemon stays bounded.
- **AC-3**: A3: The same-machine safeguards hold for a local name exactly as for an address: material that is not private to the current operating-system user, a listener that is not the daemon of that engine home, an answer that is not a daemon, and a listener that stays silent each produce the existing outcome, the credential is never sent to an unconfirmed listener and never appears in a failure or in a connection's textual form, and no daemon is started.
- **AC-4**: A4: While connecting to a same-machine daemon — by a loopback address, by an address not on the machine, by a local name, or by a name resolving outside the machine — no connection attempt is recorded to any address that is not on the local machine.
- **AC-5**: A5: A recorded address not on the local machine, or a recorded name that cannot be established as resolving only to addresses on the local machine, is refused with the existing local-access refusal, which also reports the daemon as unavailable, states that the recorded address is not local to the machine and that the connection is refused, leaves every listener untouched and discloses no credential.
- **AC-6**: A6: A local name that resolves to an address on the local machine where nothing is listening fails as a daemon that is unavailable within the bounded wait, without the library starting any process or daemon.
- **AC-7**: A7: The new behaviour is covered through the real library against a real local listener — success by a local name, success where a name resolves to several local addresses and only one answers, refusal of a name resolving outside the machine, refusal of an address outside the machine, and the absence of any connection attempt outside the machine — and the whole suite of the library completes green with no check skipped, disabled or removed.
- **AC-8**: A8: Review of the library's description of same-machine access confirms that it states that a local-name record is reached on the same machine and that a name or address not on the local machine is refused before anything is contacted, and that it no longer claims a local name is refused for not being a literal loopback address.

## Work Packages

### 1. Reaching a same-machine daemon recorded under a local name
- R1: When a same-machine daemon's recorded local interface is a host name that identifies this machine — a name that resolves only to addresses belonging to this machine, such as the machine's loopback name or the machine's own name — connecting completes against that daemon's local listener on the local machine and the daemon answers.
- R2: A connection made through a local name keeps every safeguard of same-machine access unchanged: the local access material is used only when it is private to the current operating-system user; the listener is confirmed as the daemon of that engine home before the local credential is sent; a listener that is not that daemon, does not answer as one, or stays silent fails as a daemon that is unavailable without the credential being sent; the credential never appears in a failure message or in the textual representation of a connection; the wait for the daemon stays bounded; and the library never starts a daemon.
- R3: The caller gets the same outcome for a local-name record as for a loopback address record: a same-machine connection that is not remote, names the daemon reached and the port it was reached on, reports that daemon's identity and protocol version, and stands ready for the same operations and event streams.
- A1: Connecting to a local daemon whose recorded interface is a local name completes against the local listener, the daemon answers, and the caller receives the same same-machine connection outcome as for a loopback address record, naming the daemon reached and the port used.
- A2: A local name that resolves to more than one address on the local machine, where only one of them has a listener, still reaches that listener and completes the connection, and the wait for the daemon stays bounded.
- A3: The same-machine safeguards hold for a local name exactly as for an address: material that is not private to the current operating-system user, a listener that is not the daemon of that engine home, an answer that is not a daemon, and a listener that stays silent each produce the existing outcome, the credential is never sent to an unconfirmed listener and never appears in a failure or in a connection's textual form, and no daemon is started.

### 2. Never contacting an address outside the local machine
- R4: While connecting to a same-machine daemon, no connection attempt is made to any address that is not on the local machine, whether the recorded interface is a name or an address: only addresses on the local machine are contacted; a recorded address that is not on the local machine, and a recorded name that resolves to any address outside the machine or cannot be established as resolving only to addresses on this machine, is refused before any connection attempt is made.
- R5: A recorded interface that is not on the local machine is refused with the same kind of refusal the library already gives for unusable local access material — a refusal that also reports the daemon as unavailable and states that the recorded address is not local to the machine and that the connection is refused — no listener receives any request and the credential is not disclosed. A local name that resolves to an address on the local machine where nothing answers fails as a daemon that is unavailable within the bounded wait.
- A4: While connecting to a same-machine daemon — by a loopback address, by an address not on the machine, by a local name, or by a name resolving outside the machine — no connection attempt is recorded to any address that is not on the local machine.
- A5: A recorded address not on the local machine, or a recorded name that cannot be established as resolving only to addresses on the local machine, is refused with the existing local-access refusal, which also reports the daemon as unavailable, states that the recorded address is not local to the machine and that the connection is refused, leaves every listener untouched and discloses no credential.
- A6: A local name that resolves to an address on the local machine where nothing is listening fails as a daemon that is unavailable within the bounded wait, without the library starting any process or daemon.

### 3. Proven behaviour and truthful description of same-machine access
- R6: The library's own checks exercise the new behaviour through the real library against a real listener on the local machine: connecting by a local name completes; a local name resolving to several local addresses where only one has a listener still completes; a name resolving outside the machine and an address outside the machine are both refused; and no connection attempt is recorded to an address outside the machine. The existing connection, remote-connection, streaming, operation, owner-conversation, work-event and packaging checks all pass with none skipped, disabled or deleted, and the one existing expectation that a local name is refused is replaced by the new expected behaviour for that case while refusal of non-local addresses stays checked.
- R7: The library's description of same-machine access states the behaviour as it now is — a daemon interface recorded under a local name is reached on the same machine, and a recorded name or address that is not on the local machine is refused before anything is contacted — and no longer states that a recorded name is refused merely for not being a literal loopback address.
- A7: The new behaviour is covered through the real library against a real local listener — success by a local name, success where a name resolves to several local addresses and only one answers, refusal of a name resolving outside the machine, refusal of an address outside the machine, and the absence of any connection attempt outside the machine — and the whole suite of the library completes green with no check skipped, disabled or removed.
- A8: Review of the library's description of same-machine access confirms that it states that a local-name record is reached on the same machine and that a name or address not on the local machine is refused before anything is contacted, and that it no longer claims a local name is refused for not being a literal loopback address.

## End-to-end Scope

—

## Scope Boundaries

- Reaching a same-machine daemon whose recorded local interface is a host name identifying this machine, with the same automatic trusted access as for a loopback address record.
- Keeping every same-machine safeguard for a local-name record: local material private to the current operating-system user, the listener confirmed as the daemon of that engine home before the credential is sent, the credential never disclosed, a bounded wait, and never starting a daemon.
- Never attempting a connection to any address that is not on the local machine while connecting to a same-machine daemon, and refusing a recorded address or name that cannot be established as belonging only to this machine before anything is contacted.
- Covering the new behaviour against a real local listener and keeping every existing check green without skipping, disabling or deleting one.
- Bringing the library's description of same-machine access in line with the new behaviour.
- Changing the daemon or how it records its own interface and local credential.
- Changing the daemon API contract: its operations, its real-time event streams, its versioning or its error model.
- Changing remote access: it stays explicit with a protected address and an access token, with the peer verified before the token is sent.
- Making same-machine access depend on a token or connection setting configured by the caller, or offering an untrusted same-machine mode.
- Starting, stopping, restarting or reconfiguring a daemon from the library.
- Adding any runtime dependency, or changing how the library is packaged and installed.
- Depending on a separate client program or on components outside this library to prove the behaviour.

## Risks

- A machine's own name often resolves to an interface address rather than to a loopback address and on some machines also to an address of another host; the behaviour then depends on the resolved addresses and the name is refused, which can surprise a caller.
- Local names commonly resolve to both an IPv6 and an IPv4 loopback address; a listener bound to only one of them must still be reached, so attempting only the first resolved destination would fail on a local name that resolves to several addresses.
- Widened trust surface: accepting names must not become a path that sends the local credential to another machine; contacting anything before every resolved address is confirmed local, or skipping the confirmation of the listener as the daemon of that engine home before the credential is sent, breaks the same-machine trust boundary.
- The check that currently treats a local name as a refused address must be rewritten rather than dropped; rewriting it carelessly either weakens the safeguard or leaves the new behaviour failing.
- The library's description of same-machine access currently states that only a literal loopback address is accepted and repeats that claim in its summary of refusals; leaving it makes the text contradict the behaviour, and such a contradiction is only caught by review.
- Resolving an unknown name may itself send a query off the machine before the name is refused; the requirement forbids connection attempts to addresses outside the machine and the change must stay consistent with that.

## Open Questions

- None.

## Assumptions

- A local name means a host name recorded as the daemon's local interface as opposed to an address literal; on the local machine means loopback addresses and addresses assigned to this machine's own network interfaces, while any address of another machine is outside.
- A name that also resolves to an address of another machine, and a name whose resolution cannot be completed, is treated as not local and refused even if one of its resolved addresses happens to be local.
- Name resolution may be performed by the operating system's own resolution; what must hold is that no connection attempt is ever made to an address outside the machine and that a name which cannot be shown to resolve only to local addresses is refused before anything is contacted.
- The daemon still records its own interface and the library still never starts a daemon; only the acceptance of a recorded name and the restriction of contact to addresses on this machine change.
- The connection outcome may name either the recorded local name or the local address actually contacted; the outcome does not depend on which of the two is shown as long as the daemon reached and its port are named.
- The library's description of same-machine access is part of this change because it currently states that only a literal loopback address is accepted.

## Related Documents

- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — requirements and acceptance regrouped into three cohesive work packages of at most four acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — work packages given their own titles.
- 1.3.0 — remaining implementation wording removed from the non-goals and other narrative fields.


## Summary

Reworked the test change to address the reviewer's blocking defect (unjustified test removal). The existing test `test_refuses_non_loopback_recorded_address_without_connecting` is no longer deleted: it is kept under its original name at its original position and rewritten for the new expected behaviour — it now checks that recorded non-local/unusable interfaces (`0.0.0.0`, `192.0.2.10`, `""`, `bad/host`) are refused with the existing local-access refusal that also reports the daemon as unavailable and states the address is not local to the machine, with no connection made and no credential disclosed, while the local-name case (`localhost`) moved to the new success test `test_connects_to_local_daemon_recorded_under_a_local_name`. The duplicate newly added refusal test was merged into this one so no test is removed relative to the base revision. The implementation (sdk/connection.py) and documentation (README.md) from the previous attempt are unchanged: a recorded local host name that resolves only to addresses on this machine is reached on the same machine with the same safeguards, and a recorded address or name not on this machine is refused before anything is contacted. Verified by running the connection test module (34 tests OK) and the full library suite (145 tests OK, none skipped).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `sdk/connection.py`
- `tests/test_connection.py`

## Commands

- `["python3", "-c", "import socket; print(socket.getaddrinfo('localhost', 80, type=socket.SOCK_STREAM)); print(socket.getaddrinfo('127.0.0.1', 80, type=socket.SOCK_STREAM)); import sdk.connection as c; print([c._address_on_this_machine(a) for a in ['127.0.0.1','::1','0.0.0.0','192.0.2.10','::ffff:127.0.0.1']])"]` → exit 0
- `["python3", "-c", "import socket\nfor addr in [('fe80::1', 0, 0, 1), ('::1', 0, 0, 0), ('fe80::1', 0, 0, 0)]:\n    s=socket.socket(socket.AF_INET6, socket.SOCK_STREAM)\n    try:\n        s.bind(addr); print(addr, 'ok')\n    except OSError as e:\n        print(addr, 'fail', e)\n    finally:\n        s.close()\n"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 1
- `["python3", "-c", "import socket\nfor flags in (0, socket.AI_ADDRCONFIG):\n    print(flags, socket.getaddrinfo('localhost', 80, type=socket.SOCK_STREAM, flags=flags))\n"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_connection", "-v"]` → exit 0

## Final Test Output

```
running tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000173, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_start"}
passed tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable (0.000s)
running tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command
passed tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110144, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053478, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default
passed tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default (0.053s)
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name
FORGEL_TEST_EVENT {"duration": 0.053266, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name (0.054s)
FORGEL_TEST_EVENT {"duration": 0.0538, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_recorded_under_a_local_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053886, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home
passed tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home (0.053s)
running tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default
FORGEL_TEST_EVENT {"duration": 0.053391, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default (0.059s)
running tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent
FORGEL_TEST_EVENT {"duration": 0.058513, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205697, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110151, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_confirms_the_listener_before_sending_the_credential", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting
passed tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151807, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_refuses_non_private_material_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait
passed tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait (0.256s)
running tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one
FORGEL_TEST_EVENT {"duration": 0.255878, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one (0.003s)
running tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one
FORGEL_TEST_EVENT {"duration": 0.002591, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_nothing_listening_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one (0.054s)
running tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable
FORGEL_TEST_EVENT {"duration": 0.05371, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_local_name_with_several_local_addresses_reaches_the_listening_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257486, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine
passed tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine (0.561s)
running tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one
FORGEL_TEST_EVENT {"duration": 0.56132, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_never_attempts_a_connection_outside_the_machine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00147, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user
passed tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user (0.458s)
FORGEL_TEST_EVENT {"duration": 0.457618, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting
passed tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting (0.154s)
running tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting
FORGEL_TEST_EVENT {"duration": 0.153995, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_name_that_cannot_be_resolved_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting (0.306s)
running tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting
FORGEL_TEST_EVENT {"duration": 0.305803, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_name_resolving_outside_the_machine_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting (0.611s)
running tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.611042, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait (0.256s)
running tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number
FORGEL_TEST_EVENT {"duration": 0.256403, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001563, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053057, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204835, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token
passed tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104264, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token
passed tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token (0.053s)
running tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon
FORGEL_TEST_EVENT {"duration": 0.053082, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon (0.203s)
running tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls
FORGEL_TEST_EVENT {"duration": 0.203385, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053131, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait
passed tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait (0.254s)
FORGEL_TEST_EVENT {"duration": 0.253997, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token
passed tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061756, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting (0.153s)
running tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection
FORGEL_TEST_EVENT {"duration": 0.153286, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection (0.304s)
FORGEL_TEST_EVENT {"duration": 0.303968, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_start"}
running tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting
passed tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.152269, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_finish"}

----------------------------------------------------------------------
Ran 34 tests in 5.429s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 34, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: def test_ @ tests/test_connection.py
- search_files: not local|not on the local machine|local name|localhost|_address_on_this_machine @ sdk/connection.py
- recall: from 10 — check the original expectation that was removed
- bash: grep -o 'test_refuses_non_loopback_recorded_address_without_connecting.\{0,1800\}' .forgel/agent/20261229193413_reach-a-local-daemon-addressed-by-a-loca.transcript.jsonl | head -c 4000 — find the original body of the removed test to restore or replace it properly
- search_files: test_refuses_non_loopback_recorded_address_without_connecting @ .forgel
- recall: from 7 — locate the removed test body in the earlier read of the test file
- read_file: tests/test_connection.py
- recall: from 5 — find the original removed test body in the earlier reads
- context_page: obs-11 page 2 — see the original removed test lines in the earlier read
- recall: from 5 — read the middle pages of the earlier test file read
- recall: from 5 — read the original test that was removed
- read_file: tests/test_connection.py
- read_file: sdk/connection.py
- search_files: loopback|local name|not local|localhost @ README.md
- read_file: README.md
- edit_file: tests/test_connection.py
- edit_file: tests/test_connection.py
- run: ['python3', '-m', 'unittest', 'tests.test_connection', '-v'] — verify the updated test module passes
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-t', '.', '-v'] — confirm the whole library suite stays green with none skipped

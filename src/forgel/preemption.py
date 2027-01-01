"""Step-level interruption of daemon work by owner messages.

The daemon runs every background agent through this module's checkpoint. At a
step boundary - after one act of model reasoning or one action an agent
performs - the checkpoint takes up owner messages that arrived while the work
was running. The work stays on the same stack and resumes from the step it
reached once the chat agent has handled the message.
"""

from __future__ import annotations

import contextlib
import threading
import time
from typing import Any, Callable, Iterator

from . import api_requests

# The announcements the runtime records when it takes up an owner message and
# when the background work resumes. They describe the message handling, not
# the work itself.
ANNOUNCE_TAKEN_UP = (
    "an owner message was taken up at a step boundary; "
    "background work is suspended"
)
ANNOUNCE_RESUMED = "background work resumes from the step it reached"

_state = threading.local()


class RequestInterrupted(Exception):
    """The caller of a request interrupted its work."""


class ProjectSlot:
    """One project whose background work is active on this thread."""

    def __init__(
        self,
        project: dict[str, Any],
        layout: Any,
        settings: Any,
        ledger: Any,
        client: Any,
        log: Callable[[str], None] | None,
    ) -> None:
        self.project = project
        self.layout = layout
        self.settings = settings
        self.ledger = ledger
        self.client = client
        self.log = log

    def set_client(self, client: Any) -> None:
        self.client = client


class Controller:
    """The daemon's owner-message inbox and step checkpoint."""

    def __init__(
        self,
        settings: Any,
        ledger: Any,
        log: Callable[[str], None],
        server: Any,
        client: Any,
    ) -> None:
        self.settings = settings
        self.ledger = ledger
        self.log = log
        self.server = server
        self.client = wrap_model_client(client)
        self.slots: list[ProjectSlot] = []
        # The project whose own work this controller drives. Empty for the
        # daemon's supervisor, which answers global operations itself.
        self.project_id = ""
        # How many owner messages are being handled right now. Another
        # message waits for the one in progress; background work and the work
        # of a submitted command do not hold a message back.
        self.handling = 0
        # One request at a time on this thread and its own project; requests
        # of another project run under that project's own controller.
        self.dispatch_lock = threading.RLock()

    def current_slot(self) -> ProjectSlot | None:
        return self.slots[-1] if self.slots else None

    def current_project(self) -> str:
        """The project whose request queue this controller serves."""

        if self.project_id:
            return self.project_id
        slot = self.current_slot()
        if slot is not None:
            return str(slot.project.get("id") or "")
        return ""

    def current_client(self) -> Any:
        slot = self.current_slot()
        if slot is not None and slot.client is not None:
            return slot.client
        return self.client

    def _announce(self, slot: ProjectSlot | None, action: str) -> None:
        log = slot.log if slot is not None and slot.log is not None else self.log
        project_id = (
            str(slot.project.get("id") or "") if slot is not None else ""
        )
        prefix = f"[daemon] {project_id}: " if project_id else "[daemon] "
        try:
            log(prefix + action)
        except Exception:  # noqa: BLE001 - reporting never stops the work
            pass
        if slot is None or slot.layout is None:
            return
        try:
            from . import activity

            activity.step(
                slot.layout,
                actor=activity.ACTOR_RUNTIME,
                stage="execution",
                action=action,
                target=project_id or str(slot.project.get("name") or ""),
            )
        except Exception:  # noqa: BLE001 - reporting never stops the work
            pass

    def drain(self) -> None:
        handled = False
        message = False
        slot: ProjectSlot | None = None
        while True:
            current = self.current_slot()
            kind = self._take_one()
            if kind == "deferred":
                # A message that arrived while another message was handled
                # waits for the running request to end.
                continue
            if not kind:
                break
            handled = True
            if kind == "message":
                message = True
            if current is not None:
                slot = current
        if handled and message:
            self._announce(slot, ANNOUNCE_RESUMED)

    def _serve_request(
        self,
        slot: ProjectSlot | None,
        item: tuple[Any, Any, dict[str, Any]],
    ) -> str:
        connection, reader, request = item
        owner_message = request.get("operation") == "say"
        if owner_message:
            self._announce(slot, ANNOUNCE_TAKEN_UP)
            # Only another owner message waits for this one. Work the daemon
            # performs for a submitted command yields to a waiting message at
            # its own step boundary, so it never holds that message to the
            # end of the command.
            self.handling += 1
        keep_open = False
        try:
            keep_open = bool(
                self.server.execute_request(connection, reader, request)
            )
        except Exception as exc:  # noqa: BLE001 - background work continues
            # The caller still receives an outcome: a request that could not
            # be carried out reports the internal failure.
            answer = getattr(self.server, "answer_failure", None)
            if callable(answer):
                try:
                    answer(connection, request, exc)
                except Exception:  # noqa: BLE001 - background work continues
                    pass
            try:
                self.log(
                    "[daemon] request failed: "
                    f"{type(exc).__name__}: {exc}"
                )
            except Exception:  # noqa: BLE001 - background work continues
                pass
            keep_open = False
        finally:
            if owner_message:
                self.handling -= 1
            if not keep_open:
                try:
                    connection.close()
                except OSError:
                    pass
        return "message" if owner_message else "request"

    def _take_server_request(self, slot: ProjectSlot | None) -> str | None:
        if self.server is None:
            return None
        if self.handling == 0:
            held = self.server.take_deferred()
            if held is not None:
                return self._serve_request(slot, held)
        item = self.server.take_pending_request()
        if item is None:
            return None
        connection, reader, request = item
        if request.get("operation") == "say" and self.handling > 0:
            # An owner message never interrupts the handling of
            # another message; it starts once the running one ends.
            self.server.defer_request(connection, reader, request)
            return "deferred"
        return self._serve_request(slot, item)

    def _take_project_request(self, slot: ProjectSlot | None) -> str | None:
        """Take up the next operation addressed to this project itself.

        Only this project's own queue is served; another project's operation
        and the global operations the supervisor answers are never taken here.
        A new owner message waits while another message is being handled, and
        an interruption or answer still reaches the running message at its
        step boundary.
        """

        if self.server is None:
            return None
        project_id = self.current_project()
        item = self.server.take_project_request(
            project_id, allow_say=self.handling == 0
        )
        if item is None and self.server.recent_connection():
            # A request already on the wire when the step boundary is reached
            # is taken up here instead of after the next step.
            deadline = time.monotonic() + 0.2
            while item is None and time.monotonic() < deadline:
                time.sleep(0.002)
                item = self.server.take_project_request(
                    project_id, allow_say=self.handling == 0
                )
        if item is None:
            return None
        return self._serve_request(slot, item)

    def _take_one(self) -> str:
        slot = self.current_slot()
        if self.server is not None and self.dispatch_lock.acquire(
            blocking=False
        ):
            try:
                if self.current_project():
                    started = self._take_project_request(slot)
                else:
                    started = self._take_server_request(slot)
            finally:
                self.dispatch_lock.release()
            if started is not None:
                return started
        if slot is None or self.handling > 0:
            return ""
        from . import pending

        waiting = pending.waiting(slot.layout)
        if not waiting:
            return ""
        path, message = waiting[0]
        client = slot.client or self.client
        if client is None:
            try:
                from .daemon import _project_client

                client = _project_client(
                    slot.settings, slot.layout, None, slot.log or self.log
                )
            except Exception:  # noqa: BLE001 - keep the message waiting
                client = None
        if client is None:
            return ""
        try:
            from . import model_adapters
            from .model import answers_supplied_locally, project_model_name
            from .model_profiles import adapter_for

            adapter = adapter_for(project_model_name(slot.layout.control))
            policy = model_adapters.project_policy(
                slot.settings, slot.layout.control
            )
            if not answers_supplied_locally(
                client
            ) and adapter.defer(policy, slot.settings.peak_hours):
                return ""
        except Exception:  # noqa: BLE001 - keep the message for later
            return ""
        slot.set_client(client)
        self._announce(slot, ANNOUNCE_TAKEN_UP)
        self.handling += 1
        taken = True
        try:
            from .daemon import _take_up_message

            taken = _take_up_message(
                slot.settings,
                slot.ledger,
                slot.project,
                slot.layout,
                path,
                message,
                client,
                slot.log or self.log,
            )
        except Exception:  # noqa: BLE001 - background work continues
            taken = False
        finally:
            self.handling -= 1
        return "message" if taken else ""


def _controller() -> Controller | None:
    controller = getattr(_state, "controller", None)
    return controller if isinstance(controller, Controller) else None


@contextlib.contextmanager
def daemon_scope(
    settings: Any,
    ledger: Any,
    log: Callable[[str], None],
    *,
    server: Any = None,
    client: Any = None,
) -> Iterator[Controller]:
    """Make one daemon loop the owner of owner-message handling."""

    existing = _controller()
    if existing is not None:
        if existing.server is None and server is not None:
            existing.server = server
            _attach_controller(server, existing)
        if existing.client is None and client is not None:
            existing.client = wrap_model_client(client)
        yield existing
        return
    controller = Controller(settings, ledger, log, server, client)
    if server is not None and getattr(server, "_controller", None) is None:
        _attach_controller(server, controller)
    _state.controller = controller
    try:
        yield controller
    finally:
        if getattr(_state, "controller", None) is controller:
            _state.controller = None
        if server is not None:
            _detach_controller(server, controller)


def _attach_controller(server: Any, controller: Controller) -> None:
    attach = getattr(server, "attach_controller", None)
    if callable(attach):
        try:
            attach(controller)
        except Exception:  # noqa: BLE001 - a scope never stops on a report
            pass


def _detach_controller(server: Any, controller: Controller) -> None:
    detach = getattr(server, "detach_controller", None)
    if callable(detach):
        try:
            detach(controller)
        except Exception:  # noqa: BLE001 - a scope never stops on a report
            pass


@contextlib.contextmanager
def worker_scope(
    controller: Controller, project_id: str = ""
) -> Iterator[Controller]:
    """Give one project worker thread its own checkpoint onto the daemon.

    The worker has its own current project, owner-message handling state and
    request queue, so a step in one project is suspended only by its own
    messages and its own operations, and never by another project's work.
    """

    worker = Controller(
        controller.settings,
        controller.ledger,
        controller.log,
        controller.server,
        controller.client,
    )
    worker.project_id = str(project_id or "")
    previous = getattr(_state, "controller", None)
    _state.controller = worker
    try:
        yield worker
    finally:
        if getattr(_state, "controller", None) is worker:
            _state.controller = (
                previous if isinstance(previous, Controller) else None
            )


@contextlib.contextmanager
def project_scope(
    project: dict[str, Any],
    layout: Any,
    *,
    settings: Any,
    ledger: Any,
    client: Any = None,
    log: Callable[[str], None] | None = None,
) -> Iterator[ProjectSlot | None]:
    """Name the project whose background work is running now."""

    controller = _controller()
    if controller is None:
        yield None
        return
    slot = ProjectSlot(
        project,
        layout,
        settings,
        ledger,
        wrap_model_client(client),
        log,
    )
    controller.slots.append(slot)
    try:
        yield slot
    finally:
        if controller.slots and controller.slots[-1] is slot:
            controller.slots.pop()
        elif slot in controller.slots:
            controller.slots.remove(slot)


def set_current_client(client: Any) -> None:
    """Record the client the active background work uses for owner messages."""

    controller = _controller()
    if controller is None:
        return
    wrapped = wrap_model_client(client)
    slot = controller.current_slot()
    if slot is not None:
        slot.set_client(wrapped)


def current_client() -> Any:
    """The model client of the active daemon work, if any."""

    controller = _controller()
    if controller is None:
        return None
    return controller.current_client()


def handling_owner_message() -> bool:
    controller = _controller()
    return controller is not None and controller.handling > 0


@contextlib.contextmanager
def request_execution() -> Iterator[None]:
    """Name the daemon request being carried out on this thread."""

    depth = getattr(_state, "request_depth", 0)
    _state.request_depth = depth + 1
    try:
        yield
    finally:
        _state.request_depth = depth


def serving_request() -> bool:
    """Whether this thread is carrying out a daemon request now."""

    return bool(getattr(_state, "request_depth", 0))


@contextlib.contextmanager
def background_work() -> Iterator[None]:
    """Let a waiting owner message interrupt work an owner message started.

    Once the chat agent has decided the action and the runtime carries it
    out, the message is handled: the work it started is ordinary background
    work, and a waiting owner message is taken up at its next step boundary
    instead of waiting for that work to end.
    """

    controller = _controller()
    if controller is None:
        yield
        return
    held = controller.handling
    controller.handling = 0
    try:
        yield
    finally:
        controller.handling = held


@contextlib.contextmanager
def owner_message_guard() -> Iterator[None]:
    """Keep an owner message from interrupting its own handling."""

    controller = _controller()
    if controller is None:
        yield
        return
    controller.handling += 1
    try:
        yield
    finally:
        controller.handling -= 1


def checkpoint() -> None:
    """Take up waiting client requests at the current step boundary.

    An owner message taken up here suspends the running work until the message
    is handled; a request that is not an owner message, such as an interruption
    or an answer, is served without suspending the message being handled.
    """

    controller = _controller()
    if controller is None:
        return
    controller.drain()


def interrupted() -> bool:
    """Whether the API request executing on this thread was interrupted."""

    handle = api_requests.current_request()
    return handle is not None and handle.stop.is_set()


def check_interrupted() -> None:
    """Stop the current step when the executing request was interrupted."""

    if interrupted():
        raise RequestInterrupted("the caller interrupted the request")


class PreemptibleModelClient:
    """A model client that offers a checkpoint around every model step."""

    preemption_aware = True

    def __init__(self, inner: Any) -> None:
        self.inner = inner

    def __getattr__(self, name: str) -> Any:
        return getattr(self.inner, name)

    def complete(
        self,
        messages: Any,
        model: str | None = None,
    ) -> str:
        checkpoint()
        check_interrupted()
        answer = self.inner.complete(messages, model=model)
        checkpoint()
        check_interrupted()
        return answer

    def complete_with_tools(
        self,
        messages: Any,
        tools: Any,
        model: str | None = None,
    ) -> Any:
        checkpoint()
        check_interrupted()
        reply = self.inner.complete_with_tools(messages, tools, model=model)
        checkpoint()
        check_interrupted()
        return reply

    def stream(self, messages: Any, model: str | None = None) -> Any:
        checkpoint()
        check_interrupted()
        source = self.inner.stream(messages, model=model)

        def pieces() -> Iterator[Any]:
            for piece in source:
                # While a message is being answered, a client interruption or
                # another client's request reaches the daemon between the
                # answer's pieces, before the next piece is delivered.
                if handling_owner_message():
                    checkpoint()
                    check_interrupted()
                check_interrupted()
                yield piece
                if handling_owner_message():
                    checkpoint()
                    check_interrupted()
            checkpoint()
            check_interrupted()

        return pieces()


def wrap_model_client(client: Any) -> Any:
    """Give an external client the daemon's step checkpoint, once."""

    if client is None:
        return None
    if bool(getattr(client, "preemption_aware", False)):
        return client
    return PreemptibleModelClient(client)


# One gate per project, so that project's background work and an operation
# addressed to that project never overlap, while another project proceeds.
_project_gates: dict[str, threading.RLock] = {}
_project_gates_guard = threading.Lock()
_held_projects = threading.local()


def _project_gate(project_id: str) -> threading.RLock:
    key = str(project_id)
    with _project_gates_guard:
        gate = _project_gates.get(key)
        if gate is None:
            gate = threading.RLock()
            _project_gates[key] = gate
        return gate


def acquire_project(project_id: str, timeout: float | None = None) -> bool:
    """Take the project's gate, waiting at most ``timeout`` seconds."""

    gate = _project_gate(str(project_id))
    if timeout is None:
        acquired = gate.acquire()
    else:
        acquired = gate.acquire(timeout=max(0.0, float(timeout)))
    if not acquired:
        return False
    key = str(project_id)
    counts = getattr(_held_projects, "counts", None)
    if counts is None:
        counts = {}
        _held_projects.counts = counts
    counts[key] = int(counts.get(key, 0)) + 1
    return True


def release_project(project_id: str) -> None:
    """Release one hold of the project's gate."""

    key = str(project_id)
    counts = getattr(_held_projects, "counts", None)
    if isinstance(counts, dict) and counts.get(key, 0) > 0:
        counts[key] -= 1
        if counts[key] <= 0:
            counts.pop(key, None)
    try:
        _project_gate(key).release()
    except RuntimeError:  # pragma: no cover - never release another thread
        pass


@contextlib.contextmanager
def project_work(project_id: str) -> Iterator[None]:
    """Hold one project's gate around its work or one of its operations."""

    acquire_project(project_id)
    try:
        yield
    finally:
        release_project(project_id)


def holds_project(project_id: str) -> bool:
    """Whether this thread holds the project's gate now."""

    counts = getattr(_held_projects, "counts", None)
    return isinstance(counts, dict) and counts.get(str(project_id), 0) > 0


def held_projects() -> set[str]:
    """The projects whose gates this thread holds now."""

    counts = getattr(_held_projects, "counts", None)
    if not isinstance(counts, dict):
        return set()
    return {key for key, count in counts.items() if count > 0}

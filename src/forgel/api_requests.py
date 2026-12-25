"""In-flight daemon API requests and client-requested interruption.

Every operation the daemon serves may carry a client-chosen ``request_id`` in
its request frame. The registry tracks the operations in flight in one daemon,
so an ``interrupt`` operation can name the running request it stops, and it
remembers the identifiers that already ended so a later interruption reports
that nothing was interrupted. A request registers itself while it executes and
exposes a stop flag that its work checks at every step boundary.
"""

from __future__ import annotations

import contextlib
import threading
from collections import OrderedDict
from typing import Iterator

# How many ended request identifiers one daemon remembers, so an interruption
# of an already finished request is told apart from an unknown one.
FINISHED_IDS = 256


class RequestConflict(RuntimeError):
    """Another request is already in flight under this identifier."""


class RequestHandle:
    """One running request and the stop flag a client interruption sets."""

    def __init__(
        self,
        request_id: str,
        operation: str,
        project_id: str = "",
        interruptible: bool = False,
        answerable: bool = False,
    ) -> None:
        self.request_id = request_id
        self.operation = operation
        self.project_id = project_id
        self.interruptible = bool(interruptible)
        self.answerable = bool(answerable)
        self.stop = threading.Event()
        self.interrupted = False


class Registry:
    """The requests one running daemon has in flight."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._running: dict[str, RequestHandle] = {}
        self._finished: OrderedDict[str, str] = OrderedDict()

    def begin(
        self,
        request_id: str,
        operation: str,
        project_id: str = "",
        interruptible: bool = False,
        answerable: bool = False,
    ) -> RequestHandle:
        """Track a request that starts executing now."""

        with self._lock:
            if request_id in self._running:
                raise RequestConflict(
                    f"a request with id {request_id!r} is already in flight"
                )
            handle = RequestHandle(
                request_id,
                operation,
                project_id,
                interruptible,
                answerable,
            )
            self._running[request_id] = handle
            self._finished.pop(request_id, None)
            return handle

    def finish(self, handle: RequestHandle) -> None:
        """Forget a request that ended, keeping its id as ended."""

        with self._lock:
            if self._running.get(handle.request_id) is handle:
                del self._running[handle.request_id]
            self._finished[handle.request_id] = handle.operation
            self._finished.move_to_end(handle.request_id)
            while len(self._finished) > FINISHED_IDS:
                self._finished.popitem(last=False)

    def interrupt(self, request_id: str, project_id: str = "") -> dict[str, str]:
        """Stop the named running request, or say why nothing was interrupted.

        With a project scope set, a request of any other project is not visible
        and reads as an unknown request, so one project can never affect
        another project's requests.
        """

        with self._lock:
            handle = self._running.get(request_id)
            if handle is None:
                if request_id in self._finished:
                    return {
                        "interrupted": False,
                        "reason": "finished",
                        "operation": self._finished[request_id],
                    }
                return {"interrupted": False, "reason": "unknown"}
            if project_id and handle.project_id != project_id:
                return {"interrupted": False, "reason": "unknown"}
            if not handle.interruptible:
                return {
                    "interrupted": False,
                    "reason": "not_interruptible",
                    "operation": handle.operation,
                }
            if handle.interrupted:
                return {
                    "interrupted": False,
                    "reason": "already_interrupted",
                    "operation": handle.operation,
                }
            handle.interrupted = True
            handle.stop.set()
            return {
                "interrupted": True,
                "reason": "",
                "operation": handle.operation,
            }

    def project_of(self, request_id: str) -> str:
        """The project of the named running request, or '' when none runs."""

        with self._lock:
            handle = self._running.get(str(request_id))
            return handle.project_id if handle is not None else ""

    def running(self) -> list[str]:
        with self._lock:
            return list(self._running)


_state = threading.local()


@contextlib.contextmanager
def active(handle: RequestHandle | None) -> Iterator[None]:
    """Name the request executing on this thread for its work to see."""

    if handle is None:
        yield
        return
    stack = getattr(_state, "handles", None)
    if stack is None:
        stack = []
        _state.handles = stack
    stack.append(handle)
    try:
        yield
    finally:
        if stack and stack[-1] is handle:
            stack.pop()
        elif handle in stack:
            stack.remove(handle)


def current_request() -> RequestHandle | None:
    """The request executing on this thread now, if any."""

    stack = getattr(_state, "handles", None)
    return stack[-1] if stack else None

"""Model-family adapters.

A model family owns the rules that are specific to it: the default model,
its schedule, its prices and the messages about them. The engine asks an
adapter one question before every model step — may this step start now, and
if not, when may it — and never interprets the schedule itself.

An adapter exposes that mechanism as a small interface:

- ``defer(policy, hours, now)`` — whether a step must not start now;
- ``next_allowed(policy, hours, now)`` — when it may start;
- ``step_gate(policy, hours, log)`` — a callable the runtime asks before each
  watched model call; it holds the step until it may start, without touching
  the work in progress;
- ``defer_message`` and ``status`` — the explanation shown to the owner.

``GenericAdapter`` knows no schedule and never holds work. The DeepSeek
adapter implements its published peak/off-peak windows; DeepSeek is the first
family, and another family exposes the same interface from its own adapter.
"""

from __future__ import annotations

import os
import time
from datetime import datetime, timedelta, timezone
from typing import Callable, Mapping, Protocol, Sequence

from .i18n import t as _t

UTC = timezone.utc
# A hold can be hours long. Sleep in bounded slices and re-read the wall clock
# each time: a system sleep or a clock change must not leave the runtime
# working past the moment a window closes.
SLICE_SECONDS = 60.0
POLICIES = {"off_peak", "always"}


# --------------------------------------------------------------------------
# DeepSeek's published schedule
# --------------------------------------------------------------------------

# Weekdays in UTC; peak costs twice the off-peak rate.
DEEPSEEK_WINDOWS = "1-4,6-10"
DEEPSEEK_POLICY = "off_peak"
DEEPSEEK_DISPLAY = "DeepSeek"
DEFAULT_HOURS = DEEPSEEK_WINDOWS
DEFAULT_POLICY = DEEPSEEK_POLICY


def _windows(hours: str) -> list[tuple[int, int]]:
    return parse_hours(hours) if hours.strip() else []


def parse_hours(spec: str) -> list[tuple[int, int]]:
    windows: list[tuple[int, int]] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        start, _, end = part.partition("-")
        try:
            a, b = int(start), int(end)
        except ValueError as exc:
            raise ValueError(
                f"invalid peak hours {spec!r}; expected '1-4,6-10'"
            ) from exc
        if not (0 <= a < b <= 24):
            raise ValueError(
                f"invalid peak window {a}-{b}; use 0 <= start < end <= 24"
            )
        windows.append((a, b))
    if not windows:
        raise ValueError("peak hours must not be empty")
    return windows


def hours_from_env(environ: Mapping[str, str] | None = None) -> str:
    """The effective peak windows, resolved through the settings catalog."""

    from . import settings as settings_store

    return str(
        settings_store.value("models.peak_hours", environ=environ)
    )


def policy_from_env(environ: Mapping[str, str] | None = None) -> str:
    """The effective peak policy, resolved through the settings catalog."""

    from . import settings as settings_store

    return str(
        settings_store.value("models.peak_policy", environ=environ)
    )


def _in_peak(hour: int, windows: Sequence[tuple[int, int]]) -> bool:
    return any(start <= hour < end for start, end in windows)


def is_off_peak(
    now: datetime | None = None, hours: str = DEFAULT_HOURS
) -> bool:
    moment = now or datetime.now(UTC)
    windows = _windows(hours)
    if not windows or moment.weekday() >= 5:
        return True
    return not _in_peak(moment.hour, windows)


def next_off_peak(
    now: datetime | None = None, hours: str = DEFAULT_HOURS
) -> datetime:
    moment = now or datetime.now(UTC)
    windows = _windows(hours)
    if not windows or is_off_peak(moment, hours):
        return moment
    for delta in range(1, 24 * 8):
        boundary = (moment + timedelta(hours=delta)).replace(
            minute=0, second=0, microsecond=0
        )
        if boundary.weekday() >= 5 or not _in_peak(
            boundary.hour, windows
        ):
            return boundary
    return moment + timedelta(hours=1)


def seconds_until_off_peak(
    now: datetime | None = None, hours: str = DEFAULT_HOURS
) -> float:
    moment = now or datetime.now(UTC)
    return max(0.0, (next_off_peak(moment, hours) - moment).total_seconds())


def next_peak(
    now: datetime | None = None, hours: str = DEFAULT_HOURS
) -> datetime | None:
    moment = now or datetime.now(UTC)
    windows = _windows(hours)
    if not windows:
        return None
    hour = moment.replace(minute=0, second=0, microsecond=0)
    for delta in range(0, 24 * 8):
        candidate = hour + timedelta(hours=delta)
        if candidate <= moment or candidate.weekday() >= 5:
            continue
        if not _in_peak(candidate.hour, windows):
            continue
        previous = candidate - timedelta(hours=1)
        if previous.weekday() < 5 and _in_peak(previous.hour, windows):
            continue
        return candidate
    return None


def local_time(moment: datetime, tz_name: str = "") -> str:
    if not tz_name:
        return ""
    try:
        from zoneinfo import ZoneInfo

        return moment.astimezone(ZoneInfo(tz_name)).strftime("%H:%M")
    except Exception:
        return ""


def humanize(seconds: float) -> str:
    minutes = int(seconds // 60)
    if minutes < 1:
        return "under a minute"
    if minutes < 60:
        return f"{minutes} min"
    hours, minutes = divmod(minutes, 60)
    return f"{hours}h {minutes}m" if minutes else f"{hours}h"


def _moment(moment: datetime, tz_name: str) -> str:
    local = local_time(moment, tz_name)
    base = moment.strftime("%H:%M UTC")
    return f"{base} ({local} local)" if local else base


def windows_text(hours: str = DEFAULT_HOURS) -> str:
    windows = _windows(hours)
    if not windows:
        return "no configured peak windows"
    return ", ".join(
        f"{start:02d}:00-{end:02d}:00 UTC" for start, end in windows
    )


def should_defer(
    policy: str, now: datetime | None = None, hours: str = DEFAULT_HOURS
) -> bool:
    if policy not in POLICIES:
        raise ValueError(f"unknown peak policy {policy!r}")
    return policy == "off_peak" and not is_off_peak(now, hours)


def wait_until_off_peak(
    policy: str,
    hours: str = DEFAULT_HOURS,
    *,
    log: Callable[[str], None] | None = None,
    now: Callable[[], datetime] | None = None,
    sleep: Callable[[float], None] = time.sleep,
) -> None:
    """Hold the next step of an off-peak project until the window closes.

    The work in progress is not interrupted and its state is not changed: only
    the next step waits. The window may close and open again during a long
    task, so the clock is read again on every step and this function is asked
    again each time.
    """

    if policy not in POLICIES:
        raise ValueError(f"unknown peak policy {policy!r}")
    if policy != "off_peak":
        return
    clock = now or (lambda: datetime.now(UTC))
    moment = clock()
    if is_off_peak(moment, hours):
        return
    if log is not None:
        log(defer_message(moment, hours))
    while not is_off_peak(moment, hours):
        sleep(
            min(
                max(seconds_until_off_peak(moment, hours), 1.0),
                SLICE_SECONDS,
            )
        )
        moment = clock()


def defer_message(
    now: datetime | None = None,
    hours: str = DEFAULT_HOURS,
    tz_name: str = "",
    lang: str = "en",
) -> str:
    moment = now or datetime.now(UTC)
    boundary = next_off_peak(moment, hours)
    wait = humanize(seconds_until_off_peak(moment, hours))
    return _t(
        lang,
        "peak_defer",
        model=DEEPSEEK_DISPLAY,
        windows=windows_text(hours),
        moment=_moment(boundary, tz_name),
        wait=wait,
    )


def status_text(
    policy: str,
    now: datetime | None = None,
    hours: str = DEFAULT_HOURS,
    tz_name: str = "",
    lang: str = "en",
) -> str:
    moment = now or datetime.now(UTC)
    state = _t(
        lang,
        "peak_state_off_peak"
        if is_off_peak(moment, hours)
        else "peak_state_peak",
    )
    action = _t(
        lang,
        "peak_allowed" if policy == "always" else "peak_deferred",
    )
    boundary = next_off_peak(moment, hours)
    upcoming = next_peak(moment, hours)
    lines = [
        _t(
            lang,
            "peak_policy",
            policy=policy,
            model=DEEPSEEK_DISPLAY,
        ),
        _t(
            lang,
            "peak_now",
            state=state,
            moment=_moment(moment, tz_name),
        ),
        _t(lang, "peak_windows", windows=windows_text(hours)),
        action,
        _t(
            lang,
            "peak_next_off",
            moment=_moment(boundary, tz_name),
            wait=humanize(seconds_until_off_peak(moment, hours)),
        ),
    ]
    if upcoming is not None:
        lines.append(
            _t(
                lang,
                "peak_next",
                moment=_moment(upcoming, tz_name),
            )
        )
    lines.append(_t(lang, "peak_override"))
    return "\n".join(lines)


def project_policy(settings: object, control: object) -> str:
    """The project's policy: the project configuration over the runtime one."""

    from . import settings as settings_store

    fallback = str(getattr(settings, "peak_policy", "always"))
    try:
        resolved = settings_store.resolve(
            "models.peak_policy",
            control=control,  # type: ignore[arg-type]
            environ={},
        )
    except settings_store.SettingsError:
        return fallback
    if resolved.source != settings_store.STORED:
        return fallback
    return str(resolved.value)


# --------------------------------------------------------------------------
# The adapter interface
# --------------------------------------------------------------------------


class ModelAdapter(Protocol):
    """What the engine asks a model family about its schedule."""

    def defer(
        self, policy: str, hours: str, now: datetime | None = None
    ) -> bool: ...

    def next_allowed(
        self, policy: str, hours: str, now: datetime | None = None
    ) -> datetime: ...

    def step_gate(
        self,
        policy: str,
        hours: str,
        log: Callable[[str], None] | None = None,
    ) -> Callable[[], None] | None: ...

    def defer_message(
        self,
        policy: str,
        hours: str,
        now: datetime | None = None,
        tz_name: str = "",
        lang: str = "en",
    ) -> str: ...

    def status(
        self,
        policy: str,
        hours: str,
        now: datetime | None = None,
        tz_name: str = "",
        lang: str = "en",
    ) -> str: ...


class DeepSeekAdapter:
    """DeepSeek's peak/off-peak schedule and its per-step gate."""

    def defer(
        self, policy: str, hours: str, now: datetime | None = None
    ) -> bool:
        return should_defer(policy, now=now, hours=hours)

    def next_allowed(
        self, policy: str, hours: str, now: datetime | None = None
    ) -> datetime:
        return next_off_peak(now, hours)

    def step_gate(
        self,
        policy: str,
        hours: str,
        log: Callable[[str], None] | None = None,
    ) -> Callable[[], None] | None:
        if policy != "off_peak":
            return None
        return lambda: wait_until_off_peak(policy, hours, log=log)

    def defer_message(
        self,
        policy: str,
        hours: str,
        now: datetime | None = None,
        tz_name: str = "",
        lang: str = "en",
    ) -> str:
        return defer_message(now, hours, tz_name, lang)

    def status(
        self,
        policy: str,
        hours: str,
        now: datetime | None = None,
        tz_name: str = "",
        lang: str = "en",
    ) -> str:
        return status_text(policy, now, hours, tz_name, lang)


class GenericAdapter:
    """A model family with no schedule: work is never held."""

    def defer(
        self, policy: str, hours: str, now: datetime | None = None
    ) -> bool:
        return False

    def next_allowed(
        self, policy: str, hours: str, now: datetime | None = None
    ) -> datetime:
        return now or datetime.now(UTC)

    def step_gate(
        self,
        policy: str,
        hours: str,
        log: Callable[[str], None] | None = None,
    ) -> Callable[[], None] | None:
        return None

    def defer_message(
        self,
        policy: str,
        hours: str,
        now: datetime | None = None,
        tz_name: str = "",
        lang: str = "en",
    ) -> str:
        return "This model has no schedule; work is not held."

    def status(
        self,
        policy: str,
        hours: str,
        now: datetime | None = None,
        tz_name: str = "",
        lang: str = "en",
    ) -> str:
        return (
            f"Model schedule: no schedule is known for this model family "
            f"(policy {policy})."
        )


DEEPSEEK_ADAPTER = DeepSeekAdapter()
GENERIC_ADAPTER = GenericAdapter()

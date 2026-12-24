"""Shared native tool-calling foundation for engine roles.

A role declares the actions it may take in its stage in one place. The same
declaration produces the tool definitions offered to a model service that can
call tools, and the action objects accepted from a structured free-text answer
when the service cannot. Returned calls are carried out in order and their
results are fed back to the model until the role states its final answer or
decision. An answer without a usable decision, or a tool-capable answer that
carries action markup, is asked again.

The foundation adds no limit or counter of turns, attempts or repeated actions.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Sequence

from .model import ModelMessage
from .model_output import json_objects, looks_like_tool_markup

NATIVE_TOOL_INSTRUCTION = (
    "Act only through the provided tools. Each tool call is one action; a "
    "turn may carry several calls. Tool results arrive in the next turn. "
    "Repeat while actions are needed, then state your final answer as "
    "plain text."
)

NATIVE_DECISION_INSTRUCTION = (
    "Act only through the provided tools. Each tool call is one action; a "
    "turn may carry several calls. Tool results arrive in the next turn. "
    "Repeat while actions are needed, then state the final decision by "
    "calling one of the declared decision actions."
)

TOOL_MARKUP_INSTRUCTION = (
    "That reply carried tool-call markup instead of a structured call. Use "
    "the provided tools directly, or state your final answer as plain text."
)

DECISION_TOOL_MARKUP_INSTRUCTION = (
    "That reply carried tool-call markup instead of a structured call. Use "
    "the provided tools directly and state the final decision by calling "
    "one of the declared decision actions."
)

DECISION_TEXT_MARKUP_INSTRUCTION = (
    "That reply carried tool-call markup instead of a structured call. Use "
    "the provided tools directly, or state your decision in the required "
    "form."
)


@dataclass(frozen=True)
class Action:
    """One action a role may take in its stage."""

    name: str
    description: str
    properties: Mapping[str, Any] = field(default_factory=dict)
    required: Sequence[str] = ()
    decision: bool = False

    def tool_spec(self) -> dict[str, Any]:
        """This action as a native tool definition."""

        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": dict(self.properties),
                    "required": list(self.required),
                },
            },
        }


def context_page_action(
    description: str = (
        "Read any page of a paged observation or context item named by its "
        "manifest; reading a page never repeats the inspection."
    ),
) -> Action:
    """The standard action that requests any page of paged material."""

    return Action(
        "context_page",
        description,
        {
            "key": {
                "type": "string",
                "description": "The item key named by the manifest.",
            },
            "page": {
                "type": "integer",
                "description": "The 1-based page number to read.",
            },
        },
        ["key", "page"],
    )


@dataclass(frozen=True)
class ParsedAction:
    """An action object read from a structured free-text answer."""

    name: str
    arguments: dict[str, Any]
    error: str = ""


class ActionDeclaration:
    """The single set of actions a role may take in its stage."""

    def __init__(self, actions: Sequence[Action]) -> None:
        seen: set[str] = set()
        for action in actions:
            name = str(action.name or "").strip()
            if not name:
                raise ValueError("an action must have a name")
            if name in seen:
                raise ValueError(f"duplicate action name: {name!r}")
            seen.add(name)
        self._actions = tuple(actions)
        self._names = tuple(str(action.name).strip() for action in actions)
        self._decision_names = tuple(
            str(action.name).strip()
            for action in actions
            if action.decision
        )

    @property
    def actions(self) -> tuple[Action, ...]:
        return self._actions

    @property
    def names(self) -> tuple[str, ...]:
        return self._names

    @property
    def decision_names(self) -> tuple[str, ...]:
        """Declared actions that state the role's decision."""

        return self._decision_names

    def __contains__(self, name: object) -> bool:
        return str(name) in self._names

    def __bool__(self) -> bool:
        return bool(self._actions)

    def __len__(self) -> int:
        return len(self._actions)

    def tool_specs(self) -> list[dict[str, Any]]:
        """The declared actions as native tool definitions, in order."""

        return [action.tool_spec() for action in self._actions]

    def parse_text(self, raw: str) -> list[ParsedAction]:
        """Declared action objects in a structured free-text answer.

        An object with an ``action`` field is an action request. A name the
        role did not declare is kept with an error so the model can be told
        the call failed; an object without an ``action`` field is not an
        action request.
        """

        parsed: list[ParsedAction] = []
        for item in json_objects(raw):
            if "action" not in item:
                continue
            value = item.get("action")
            if not isinstance(value, str) or not value.strip():
                parsed.append(
                    ParsedAction(
                        "",
                        {},
                        "the action name must be a non-empty string",
                    )
                )
                continue
            name = value.strip()
            arguments = {
                key: value
                for key, value in item.items()
                if key != "action"
            }
            if name not in self._names:
                parsed.append(
                    ParsedAction(
                        name,
                        arguments,
                        f"unknown action {name!r}; available actions: "
                        + ", ".join(self._names),
                    )
                )
                continue
            parsed.append(ParsedAction(name, arguments))
        return parsed


@dataclass(frozen=True)
class DecisionRule:
    """How one role reads its single decision from calls or a plain answer.

    The role marks its decision actions with its one ``ActionDeclaration``.
    ``from_call`` turns a returned call to one of those actions into the
    decision the role already produces. ``from_text`` reads the same decision
    from a plain free-text answer. Each returns ``(decision, "")``, or
    ``(None, reason)`` when the input carries no usable decision.
    """

    from_call: Callable[
        [str, Mapping[str, Any]], tuple[Any | None, str]
    ]
    from_text: Callable[[str], tuple[Any | None, str]]


def _decision_instruction(error: str, native: bool) -> str:
    reason = f": {error}" if error else ""
    if native:
        return (
            "That reply carried no usable decision"
            + reason
            + ". Call one of the declared decision actions now."
        )
    return (
        "That reply carried no usable decision"
        + reason
        + ". State your decision in the required form now."
    )


def _supports_tools(client: Any) -> bool:
    if not bool(getattr(client, "supports_tools", False)):
        return False
    return callable(getattr(client, "complete_with_tools", None))


def _result_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if value is None:
        return ""
    return json.dumps(value, ensure_ascii=False)


def _failed(reason: str) -> str:
    return f"call failed: {reason}"


def _native_call(
    call: Any, declaration: ActionDeclaration
) -> tuple[ParsedAction | None, str]:
    """Turn one returned native call into an action, or a failure result."""

    name = str(getattr(call, "name", "") or "").strip()
    if name not in declaration:
        return None, _failed(
            f"unknown action {name!r}; available actions: "
            + ", ".join(declaration.names)
        )
    raw_arguments = getattr(call, "arguments", "{}")
    if isinstance(raw_arguments, Mapping):
        arguments: Any = dict(raw_arguments)
    elif isinstance(raw_arguments, str) or raw_arguments is None:
        try:
            arguments = json.loads(raw_arguments or "{}")
        except (json.JSONDecodeError, TypeError) as exc:
            return None, _failed(
                f"arguments for {name!r} are not valid JSON: {exc}"
            )
    else:
        return None, _failed(
            f"arguments for {name!r} cannot be interpreted"
        )
    if not isinstance(arguments, dict):
        return None, _failed(
            f"arguments for {name!r} must be a JSON object"
        )
    return ParsedAction(name, arguments), ""


def _run_native(
    client: Any,
    conversation: list[ModelMessage],
    declaration: ActionDeclaration,
    dispatch: Callable[[str, Mapping[str, Any]], Any],
    model: str | None,
) -> str:
    conversation.append(ModelMessage("user", NATIVE_TOOL_INSTRUCTION))
    while True:
        reply = client.complete_with_tools(
            conversation, declaration.tool_specs(), model=model
        )
        calls = tuple(getattr(reply, "tool_calls", ()) or ())
        text = str(getattr(reply, "text", "") or "")
        if not calls:
            if looks_like_tool_markup(text):
                conversation.append(ModelMessage("assistant", text))
                conversation.append(
                    ModelMessage("user", TOOL_MARKUP_INSTRUCTION)
                )
                continue
            return text
        conversation.append(
            ModelMessage("assistant", text, tool_calls=calls)
        )
        for call in calls:
            from . import preemption

            preemption.checkpoint()
            call_id = str(getattr(call, "id", "") or "")
            action, failure = _native_call(call, declaration)
            if action is None:
                conversation.append(
                    ModelMessage("tool", failure, tool_call_id=call_id)
                )
                continue
            result = dispatch(action.name, action.arguments)
            conversation.append(
                ModelMessage(
                    "tool", _result_text(result), tool_call_id=call_id
                )
            )
            preemption.checkpoint()


def _run_text(
    client: Any,
    conversation: list[ModelMessage],
    declaration: ActionDeclaration,
    dispatch: Callable[[str, Mapping[str, Any]], Any],
    model: str | None,
) -> str:
    while True:
        raw = str(client.complete(conversation, model=model) or "")
        actions = declaration.parse_text(raw) if declaration else []
        if not actions:
            return raw
        conversation.append(ModelMessage("assistant", raw))
        for action in actions:
            from . import preemption

            preemption.checkpoint()
            if action.error:
                text = _failed(action.error)
                label = action.name or "action"
            else:
                result = dispatch(action.name, action.arguments)
                text = _result_text(result)
                label = action.name
            conversation.append(
                ModelMessage("user", f"Result of {label}:\n{text}")
            )
            preemption.checkpoint()


def run_role(
    client: Any,
    messages: Sequence[ModelMessage],
    declaration: ActionDeclaration,
    dispatch: Callable[[str, Mapping[str, Any]], Any],
    model: str | None = None,
) -> str:
    """Run one role turn against a model service and return its final answer.

    When the service reports native tool-calling support, the declared
    actions are offered as tools and returned calls are carried out in order
    with each result fed back to the model. Otherwise the model answers
    through the existing text path and the same declaration accepts the
    action objects in that answer. In both cases the role's final answer is
    returned unchanged.
    """

    conversation = list(messages)
    if declaration and _supports_tools(client):
        return _run_native(client, conversation, declaration, dispatch, model)
    return _run_text(client, conversation, declaration, dispatch, model)


def _run_native_decision(
    client: Any,
    conversation: list[ModelMessage],
    declaration: ActionDeclaration,
    decision_names: tuple[str, ...],
    rule: DecisionRule,
    dispatch: Callable[[str, Mapping[str, Any]], Any],
    model: str | None,
) -> Any:
    instruction = (
        NATIVE_DECISION_INSTRUCTION
        if decision_names
        else NATIVE_TOOL_INSTRUCTION
    )
    conversation.append(ModelMessage("user", instruction))
    while True:
        reply = client.complete_with_tools(
            conversation, declaration.tool_specs(), model=model
        )
        calls = tuple(getattr(reply, "tool_calls", ()) or ())
        text = str(getattr(reply, "text", "") or "")
        if not calls:
            if looks_like_tool_markup(text):
                conversation.append(ModelMessage("assistant", text))
                conversation.append(
                    ModelMessage(
                        "user",
                        DECISION_TOOL_MARKUP_INSTRUCTION
                        if decision_names
                        else DECISION_TEXT_MARKUP_INSTRUCTION,
                    )
                )
                continue
            if decision_names:
                conversation.append(ModelMessage("assistant", text))
                conversation.append(
                    ModelMessage(
                        "user",
                        _decision_instruction(
                            "the decision must be called as a declared tool",
                            True,
                        ),
                    )
                )
                continue
            decision, error = rule.from_text(text)
            if decision is not None:
                return decision
            conversation.append(ModelMessage("assistant", text))
            conversation.append(
                ModelMessage("user", _decision_instruction(error, False))
            )
            continue
        conversation.append(
            ModelMessage("assistant", text, tool_calls=calls)
        )
        chosen: Any = None
        decided = False
        for call in calls:
            from . import preemption

            preemption.checkpoint()
            call_id = str(getattr(call, "id", "") or "")
            action, failure = _native_call(call, declaration)
            if action is None:
                conversation.append(
                    ModelMessage("tool", failure, tool_call_id=call_id)
                )
            elif action.name in decision_names:
                decision, error = rule.from_call(
                    action.name, action.arguments
                )
                if decision is None:
                    conversation.append(
                        ModelMessage(
                            "tool", _failed(error), tool_call_id=call_id
                        )
                    )
                else:
                    chosen, decided = decision, True
                    conversation.append(
                        ModelMessage(
                            "tool",
                            f"decision recorded: {action.name}",
                            tool_call_id=call_id,
                        )
                    )
            else:
                result = dispatch(action.name, action.arguments)
                conversation.append(
                    ModelMessage(
                        "tool", _result_text(result), tool_call_id=call_id
                    )
                )
            preemption.checkpoint()
        if decided:
            return chosen


def _run_text_decision(
    client: Any,
    conversation: list[ModelMessage],
    declaration: ActionDeclaration,
    decision_names: tuple[str, ...],
    rule: DecisionRule,
    dispatch: Callable[[str, Mapping[str, Any]], Any],
    model: str | None,
) -> Any:
    while True:
        raw = str(client.complete(conversation, model=model) or "")
        actions = declaration.parse_text(raw) if declaration else []
        if not actions:
            decision, error = rule.from_text(raw)
            if decision is not None:
                return decision
            conversation.append(ModelMessage("assistant", raw))
            conversation.append(
                ModelMessage("user", _decision_instruction(error, False))
            )
            continue
        conversation.append(ModelMessage("assistant", raw))
        chosen: Any = None
        decided = False
        for action in actions:
            from . import preemption

            preemption.checkpoint()
            label = action.name or "action"
            if action.error:
                text = _failed(action.error)
            elif action.name in decision_names:
                decision, error = rule.from_call(
                    action.name, action.arguments
                )
                if decision is None:
                    text = _failed(error)
                else:
                    chosen, decided = decision, True
                    text = "decision recorded"
            else:
                text = _result_text(
                    dispatch(action.name, action.arguments)
                )
            conversation.append(
                ModelMessage("user", f"Result of {label}:\n{text}")
            )
            preemption.checkpoint()
        if decided:
            return chosen


def run_decision(
    client: Any,
    messages: Sequence[ModelMessage],
    declaration: ActionDeclaration,
    rule: DecisionRule,
    dispatch: Callable[[str, Mapping[str, Any]], Any],
    model: str | None = None,
) -> Any:
    """Run one single-decision role turn and return its decision unchanged.

    The role declares the actions allowed at its stage once. On a service
    that supports native tool calling, those actions are offered as tools and
    returned calls are executed in order; a call to a declared decision action
    states the role's decision and a non-decision call's result is fed back
    before the model is asked again. When the service has no tool support, or
    the role declares no actions, the same declaration accepts action objects
    and the decision from the free-text answer. An answer that states no
    usable decision, or a tool-capable answer that carries action markup, is
    asked again, and the layer introduces no counter or limit of its own.
    """

    conversation = list(messages)
    decision_names = declaration.decision_names
    if declaration and _supports_tools(client):
        return _run_native_decision(
            client,
            conversation,
            declaration,
            decision_names,
            rule,
            dispatch,
            model,
        )
    return _run_text_decision(
        client,
        conversation,
        declaration,
        decision_names,
        rule,
        dispatch,
        model,
    )

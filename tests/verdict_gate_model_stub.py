from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class ToolCall:
    name: str
    arguments: Dict[str, Any]


@dataclass
class ModelResponse:
    text: str = ""
    tool_calls: List[ToolCall] = field(default_factory=list)
    supports_tools: bool = True


class ToolCallingModelStub:
    """Deterministic in-memory model service double.

    Configure either:
      - selected_tool=("decision_name", {...}) for a native structured tool call;
      - text_response="..." for a text fallback or non-tool answer.

    No network, provider SDK, credentials or external process is used.
    """

    def __init__(
        self,
        *,
        selected_tool: Optional[tuple[str, Dict[str, Any]]] = None,
        text_response: str = "",
        supports_tools: bool = True,
    ) -> None:
        self.selected_tool = selected_tool
        self.text_response = text_response
        self.supports_tools = supports_tools
        self.requests: List[Dict[str, Any]] = []

    def complete(
        self,
        messages: List[Dict[str, Any]],
        *,
        tools: Optional[List[Dict[str, Any]]] = None,
        tool_choice: Optional[Any] = None,
    ) -> ModelResponse:
        tools = list(tools or [])
        self.requests.append(
            {
                "messages": list(messages),
                "tools": tools,
                "tool_choice": tool_choice,
            }
        )

        if not self.supports_tools:
            return ModelResponse(
                text=self.text_response,
                tool_calls=[],
                supports_tools=False,
            )

        if self.selected_tool is not None:
            name, arguments = self.selected_tool
            declared_names = {
                tool.get("name")
                for tool in tools
                if isinstance(tool, dict) and "name" in tool
            }
            if name not in declared_names:
                raise AssertionError(
                    f"Stub selected undeclared tool {name!r}; declared={sorted(declared_names)!r}"
                )
            return ModelResponse(
                text="",
                tool_calls=[ToolCall(name=name, arguments=dict(arguments))],
                supports_tools=True,
            )

        return ModelResponse(
            text=self.text_response,
            tool_calls=[],
            supports_tools=True,
        )

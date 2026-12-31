"""A local reference consumer for decoded Chat Completions function calls."""

import json
from dataclasses import dataclass, field
from typing import Callable

from openai.types.chat import ChatCompletionChunk


class IncompleteChoice(ValueError):
    """The input cannot certify completion of a choice."""


@dataclass(frozen=True)
class Call:
    choice: int
    index: int
    call_id: str
    name: str
    arguments: str
    parsed: dict


@dataclass
class _Pending:
    ids: list[str] = field(default_factory=list)
    names: list[str] = field(default_factory=list)
    parts: list[str] = field(default_factory=list)
    function: bool = False


def _invalid_constant(text: str):
    raise ValueError(f"Non-JSON constant {text}")


class Receiver:
    """Use a fresh receiver per stream. Discard it after any error."""

    def __init__(self, choices: int, validate: Callable[[str, dict], None]):
        if choices < 1:
            raise ValueError("Expected at least one choice")
        self.pending = {i: {} for i in range(choices)}
        self.validate = validate

    def feed(self, chunk: ChatCompletionChunk) -> list[Call]:
        ready = []
        for part in chunk.choices:
            choice = part.index
            if choice not in self.pending:
                raise IncompleteChoice("Unexpected or already finished choice")
            calls = self.pending[choice]
            for delta in part.delta.tool_calls or ():
                if delta.index < 0 or delta.type not in (None, "function"):
                    raise IncompleteChoice("Unsupported call")
                item = calls.setdefault(delta.index, _Pending())
                item.function |= delta.type == "function"
                if delta.id:
                    item.ids.append(delta.id)
                if delta.function is not None:
                    if delta.function.name:
                        item.names.append(delta.function.name)
                    if delta.function.arguments:
                        item.parts.append(delta.function.arguments)

            # A terminal chunk may contain the last argument fragments.
            if part.finish_reason is None:
                continue
            if part.finish_reason == "stop" and not calls:
                del self.pending[choice]
                continue
            if part.finish_reason != "tool_calls" or not calls:
                raise IncompleteChoice(f"Cannot finalize on {part.finish_reason!r}")

            ids = set()
            for index in range(len(calls)):
                item = calls.get(index)
                if item is None or not item.function or not item.names or not item.ids:
                    raise IncompleteChoice("Missing identity or nonconsecutive call index")
                call_id = "".join(item.ids)
                if call_id in ids:
                    raise IncompleteChoice("Duplicate call ID in one choice")
                ids.add(call_id)
                name = "".join(item.names)
                raw = "".join(item.parts)
                value = json.loads(raw, parse_constant=_invalid_constant)
                if not isinstance(value, dict):
                    raise IncompleteChoice("Expected an argument object")
                self.validate(name, value)
                ready.append(Call(choice, index, call_id, name, raw, value))
            del self.pending[choice]
        return ready

    def end(self) -> None:
        if self.pending:
            raise IncompleteChoice("Stream ended before all choices finished")

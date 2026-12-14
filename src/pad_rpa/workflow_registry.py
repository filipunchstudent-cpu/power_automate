from collections.abc import Callable, Mapping
from types import MappingProxyType
from typing import Any

from pad_rpa.errors import UnknownWorkflowError
from pad_rpa.workflows.prepare_text import run as prepare_text

WorkflowHandler = Callable[[dict[str, Any]], Any]

_WORKFLOWS: Mapping[str, WorkflowHandler] = MappingProxyType(
    {
        "prepare_text": prepare_text,
    }
)


def dispatch_workflow(name: str, payload: dict[str, Any]) -> Any:
    handler = _WORKFLOWS.get(name)
    if handler is None:
        raise UnknownWorkflowError(f"El workflow '{name}' no está registrado.")

    return handler(payload)


from collections.abc import Callable, Mapping
from types import MappingProxyType
from typing import Any

from pad_rpa.errors import UnknownActionError, ValidationError
from pad_rpa.functions.text import normalize_text

ActionHandler = Callable[[dict[str, Any]], Any]


def _normalize_text(payload: dict[str, Any]) -> str:
    if "text" not in payload:
        raise ValidationError("Falta el campo requerido 'text'.")

    return normalize_text(payload["text"])


_ACTIONS: Mapping[str, ActionHandler] = MappingProxyType(
    {
        "normalize_text": _normalize_text,
    }
)


def dispatch(action: str, payload: dict[str, Any]) -> Any:
    handler = _ACTIONS.get(action)
    if handler is None:
        raise UnknownActionError(f"La acción '{action}' no está registrada.")

    return handler(payload)


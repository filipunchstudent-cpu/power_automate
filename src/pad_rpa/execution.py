import json
import logging
from collections.abc import Callable, Mapping
from typing import Any

from pad_rpa.errors import AutomationError, ValidationError

_LOGGER = logging.getLogger(__name__)
Dispatcher = Callable[[str, dict[str, Any]], Any]
Executor = Callable[[Any], dict[str, Any]]


def execute_request(request: Any, selector_field: str, dispatcher: Dispatcher) -> dict[str, Any]:
    try:
        if not isinstance(request, Mapping):
            raise ValidationError("La solicitud debe ser un objeto JSON.")

        selector = request.get(selector_field)
        payload = request.get("payload", {})
        if not isinstance(selector, str) or not selector.strip():
            raise ValidationError(f"El campo '{selector_field}' debe ser un texto no vacío.")
        if not isinstance(payload, dict):
            raise ValidationError("El campo 'payload' debe ser un objeto JSON.")

        result = dispatcher(selector, payload)
        return {"ok": True, "result": result}
    except AutomationError as error:
        return {
            "ok": False,
            "error": {"code": error.code, "message": str(error)},
        }
    except Exception:
        _LOGGER.exception("Error inesperado al ejecutar una operación RPA.")
        return {
            "ok": False,
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "Ocurrió un error interno al ejecutar la operación.",
            },
        }


def execute_json_request(request_json: str, executor: Executor) -> str:
    try:
        request = json.loads(request_json)
    except (json.JSONDecodeError, TypeError):
        response: dict[str, Any] = {
            "ok": False,
            "error": {"code": "INVALID_JSON", "message": "La solicitud no es JSON válido."},
        }
    else:
        response = executor(request)

    try:
        return json.dumps(response, ensure_ascii=False, separators=(",", ":"))
    except (TypeError, ValueError):
        _LOGGER.exception("La operación produjo un resultado que no se puede serializar a JSON.")
        return json.dumps(
            {
                "ok": False,
                "error": {
                    "code": "INVALID_RESULT",
                    "message": "La operación produjo un resultado no serializable a JSON.",
                },
            },
            ensure_ascii=False,
            separators=(",", ":"),
        )


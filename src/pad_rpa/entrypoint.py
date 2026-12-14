import json
import logging
from pathlib import Path
from typing import Any

from pad_rpa.execution import execute_json_request, execute_request
from pad_rpa.registry import dispatch

_LOGGER = logging.getLogger(__name__)


def execute(request: Any) -> dict[str, Any]:
    """Ejecuta una acción registrada y devuelve una respuesta estable para PAD."""
    return execute_request(request, "action", dispatch)


def execute_json(request_json: str) -> str:
    """Acepta y devuelve JSON en texto, formato práctico para PAD."""
    return execute_json_request(request_json, execute)


def execute_file(request_path: str | Path) -> str:
    """Lee una solicitud JSON UTF-8 de archivo y devuelve la respuesta JSON."""
    try:
        request_json = Path(request_path).read_text(encoding="utf-8")
    except OSError:
        _LOGGER.exception("No se pudo leer el archivo de solicitud para PAD.")
        response = {
            "ok": False,
            "error": {
                "code": "REQUEST_FILE_ERROR",
                "message": "No se pudo leer el archivo de solicitud.",
            },
        }
        return json.dumps(response, ensure_ascii=False, separators=(",", ":"))

    return execute_json(request_json)


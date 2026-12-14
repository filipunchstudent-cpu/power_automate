from typing import Any

from pad_rpa.execution import execute_json_request, execute_request
from pad_rpa.workflow_registry import dispatch_workflow


def execute_workflow(request: Any) -> dict[str, Any]:
    """Ejecuta un workflow Python registrado sin depender de PAD."""
    return execute_request(request, "workflow", dispatch_workflow)


def execute_workflow_json(request_json: str) -> str:
    """Ejecuta una solicitud de workflow y devuelve la respuesta como JSON."""
    return execute_json_request(request_json, execute_workflow)


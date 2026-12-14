"""Funciones reutilizables y adaptadores para Power Automate Desktop."""

from pad_rpa.entrypoint import execute, execute_file, execute_json
from pad_rpa.functions.text import normalize_text
from pad_rpa.workflow_entrypoint import execute_workflow, execute_workflow_json

__all__ = [
    "execute",
    "execute_file",
    "execute_json",
    "execute_workflow",
    "execute_workflow_json",
    "normalize_text",
]


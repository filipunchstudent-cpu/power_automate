from typing import Any

from pad_rpa.errors import ValidationError
from pad_rpa.functions.text import normalize_text


def run(payload: dict[str, Any]) -> dict[str, Any]:
    """Ejemplo de workflow que compone transformación y validación."""
    if "text" not in payload:
        raise ValidationError("Falta el campo requerido 'text'.")

    normalized_text = normalize_text(payload["text"])
    if not normalized_text:
        raise ValidationError("El texto no puede quedar vacío después de normalizarlo.")

    return {
        "normalized_text": normalized_text,
        "character_count": len(normalized_text),
    }


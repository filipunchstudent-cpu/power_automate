from pad_rpa.errors import ValidationError


def normalize_text(value: str) -> str:
    """Quita espacios externos y reduce secuencias de espacios a uno."""
    if not isinstance(value, str):
        raise ValidationError("El campo 'text' debe ser texto.")

    return " ".join(value.split())


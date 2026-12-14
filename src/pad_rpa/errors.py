class AutomationError(Exception):
    """Error esperado que puede devolverse de forma segura a PAD."""

    code = "AUTOMATION_ERROR"


class ValidationError(AutomationError):
    code = "VALIDATION_ERROR"


class UnknownActionError(AutomationError):
    code = "UNKNOWN_ACTION"


class UnknownWorkflowError(AutomationError):
    code = "UNKNOWN_WORKFLOW"


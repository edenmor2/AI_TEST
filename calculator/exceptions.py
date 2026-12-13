"""
Custom exceptions for the CLI calculator.

Hierarchy:
    CalcError
    ├── InvalidOperandError
    ├── InvalidOperatorError
    └── DivisionByZeroError
"""


class CalcError(Exception):
    """Base class for all calculator errors."""


class InvalidOperandError(CalcError):
    """Raised when a token cannot be interpreted as a numeric operand.

    This includes non-numeric strings and boolean values, which Python
    would otherwise silently coerce to 0.0 / 1.0 via int→float promotion.
    """

    def __init__(self, token: str) -> None:
        self.token = token
        super().__init__(f"Invalid operand: '{token}' is not a number.")


class InvalidOperatorError(CalcError):
    """Raised when an operator is not one of: +  -  *  /"""

    def __init__(self, operator: str) -> None:
        self.operator = operator
        super().__init__(
            f"Invalid operator: '{operator}'. Supported operators are +, -, *, /."
        )


class DivisionByZeroError(CalcError):
    """Raised when a division by zero is attempted."""

    def __init__(self) -> None:
        super().__init__("Division by zero is not allowed.")

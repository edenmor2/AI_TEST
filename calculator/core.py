"""
Core arithmetic logic for the CLI calculator.

Contract:
  - Accepts only plain float operands. Booleans must be rejected upstream
    (in parser.py) before reaching this layer, because bool is a subclass
    of int which is implicitly convertible to float in Python.
  - A secondary bool guard here ensures calculate() is safe to call directly
    (e.g. from unit tests) without relying on the parser as a gatekeeper.
  - No I/O, no global state — pure functions only.
"""

from calculator.exceptions import DivisionByZeroError, InvalidOperandError, InvalidOperatorError

SUPPORTED_OPERATORS: frozenset[str] = frozenset({"+", "-", "*", "/"})


def calculate(a: float, operator: str, b: float) -> float:
    """Evaluate a binary arithmetic expression and return the result.

    Args:
        a:        Left operand (must not be a bool).
        operator: One of '+', '-', '*', '/'.
        b:        Right operand (must not be a bool).

    Returns:
        The result as a float.

    Raises:
        InvalidOperandError:  If *a* or *b* is a boolean.
        InvalidOperatorError: If *operator* is not in SUPPORTED_OPERATORS.
        DivisionByZeroError:  If *operator* is '/' and *b* is zero.
    """
    if isinstance(a, bool) or isinstance(b, bool):
        bad = repr(a) if isinstance(a, bool) else repr(b)
        raise InvalidOperandError(bad)

    if operator not in SUPPORTED_OPERATORS:
        raise InvalidOperatorError(operator)

    if operator == "/" and b == 0:
        raise DivisionByZeroError()

    match operator:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return a / b

    # Unreachable — satisfies type checkers that require exhaustive returns.
    raise InvalidOperatorError(operator)  # pragma: no cover

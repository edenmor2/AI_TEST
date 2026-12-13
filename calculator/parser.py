"""
Input parser for the CLI calculator.

Responsibility: turn a raw input string into a typed (float, str, float) tuple.
Operator validation is intentionally left to core.calculate so that the two
layers have non-overlapping concerns.
"""

from calculator.exceptions import InvalidOperandError


def parse(line: str) -> tuple[float, str, float]:
    """Parse a whitespace-separated expression into (operand, operator, operand).

    Expected format:  <number> <operator> <number>
    Example:          "3.5 * 2"

    Args:
        line: Raw input string from the user.

    Returns:
        A three-tuple of (left operand as float, operator string, right operand as float).

    Raises:
        ValueError:          If the line does not contain exactly three tokens.
        InvalidOperandError: If either operand token is not a plain numeric value,
                             including the strings 'True' and 'False'.
    """
    tokens = line.split()

    if len(tokens) != 3:
        raise ValueError(
            f"Expected '<number> <operator> <number>', got {len(tokens)} token(s): '{line.strip()}'"
        )

    left_token, operator, right_token = tokens

    return _to_float(left_token), operator, _to_float(right_token)


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

_BOOL_STRINGS: frozenset[str] = frozenset({"True", "False", "true", "false"})


def _to_float(token: str) -> float:
    """Convert a string token to float, rejecting boolean-like strings explicitly.

    Args:
        token: A single whitespace-free string token.

    Returns:
        The token cast to float.

    Raises:
        InvalidOperandError: If the token is a boolean string or cannot be
                             converted to float.
    """
    if token in _BOOL_STRINGS:
        raise InvalidOperandError(token)

    try:
        return float(token)
    except ValueError:
        raise InvalidOperandError(token)

"""
CLI Calculator package.

Public re-exports for convenience:
  from calculator import calculate, parse, CalcError
"""

from calculator.core import calculate
from calculator.parser import parse
from calculator.exceptions import (
    CalcError,
    DivisionByZeroError,
    InvalidOperandError,
    InvalidOperatorError,
)

__all__ = [
    "calculate",
    "parse",
    "CalcError",
    "DivisionByZeroError",
    "InvalidOperandError",
    "InvalidOperatorError",
]

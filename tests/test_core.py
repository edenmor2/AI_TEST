"""Unit tests for calculator.core.calculate."""

import pytest

from calculator.core import calculate, SUPPORTED_OPERATORS
from calculator.exceptions import (
    DivisionByZeroError,
    InvalidOperandError,
    InvalidOperatorError,
)


# ---------------------------------------------------------------------------
# Happy path — all four operators
# ---------------------------------------------------------------------------


class TestAddition:
    def test_positive_integers(self):
        assert calculate(3.0, "+", 5.0) == 8.0

    def test_negative_operands(self):
        assert calculate(-4.0, "+", -6.0) == -10.0

    def test_mixed_sign(self):
        assert calculate(-3.0, "+", 10.0) == 7.0

    def test_floats(self):
        assert calculate(1.1, "+", 2.2) == pytest.approx(3.3)

    def test_zero_identity(self):
        assert calculate(0.0, "+", 99.0) == 99.0


class TestSubtraction:
    def test_positive_integers(self):
        assert calculate(10.0, "-", 4.0) == 6.0

    def test_result_is_negative(self):
        assert calculate(3.0, "-", 7.0) == -4.0

    def test_negative_operands(self):
        assert calculate(-5.0, "-", -3.0) == -2.0

    def test_floats(self):
        assert calculate(5.5, "-", 2.2) == pytest.approx(3.3)

    def test_subtract_self(self):
        assert calculate(42.0, "-", 42.0) == 0.0


class TestMultiplication:
    def test_positive_integers(self):
        assert calculate(3.0, "*", 7.0) == 21.0

    def test_multiply_by_zero(self):
        assert calculate(99.0, "*", 0.0) == 0.0

    def test_negative_times_positive(self):
        assert calculate(-4.0, "*", 5.0) == -20.0

    def test_negative_times_negative(self):
        assert calculate(-3.0, "*", -3.0) == 9.0

    def test_floats(self):
        assert calculate(1.5, "*", 4.0) == pytest.approx(6.0)


class TestDivision:
    def test_exact_division(self):
        assert calculate(9.0, "/", 3.0) == 3.0

    def test_fractional_result(self):
        assert calculate(10.0, "/", 4.0) == pytest.approx(2.5)

    def test_negative_dividend(self):
        assert calculate(-9.0, "/", 3.0) == -3.0

    def test_negative_divisor(self):
        assert calculate(9.0, "/", -3.0) == -3.0

    def test_both_negative(self):
        assert calculate(-8.0, "/", -2.0) == 4.0

    def test_float_operands(self):
        assert calculate(7.5, "/", 2.5) == pytest.approx(3.0)


# ---------------------------------------------------------------------------
# Division by zero
# ---------------------------------------------------------------------------


class TestDivisionByZero:
    def test_raises_division_by_zero_error(self):
        with pytest.raises(DivisionByZeroError):
            calculate(1.0, "/", 0.0)

    def test_is_calc_error_subclass(self):
        from calculator.exceptions import CalcError
        with pytest.raises(CalcError):
            calculate(1.0, "/", 0.0)

    def test_negative_dividend_by_zero(self):
        with pytest.raises(DivisionByZeroError):
            calculate(-5.0, "/", 0.0)

    def test_zero_divided_by_zero(self):
        with pytest.raises(DivisionByZeroError):
            calculate(0.0, "/", 0.0)

    def test_error_message(self):
        with pytest.raises(DivisionByZeroError, match="zero"):
            calculate(1.0, "/", 0.0)


# ---------------------------------------------------------------------------
# Invalid operator
# ---------------------------------------------------------------------------


class TestInvalidOperator:
    def test_caret(self):
        with pytest.raises(InvalidOperatorError):
            calculate(2.0, "^", 3.0)

    def test_percent(self):
        with pytest.raises(InvalidOperatorError):
            calculate(10.0, "%", 3.0)

    def test_word_operator(self):
        with pytest.raises(InvalidOperatorError):
            calculate(1.0, "plus", 2.0)

    def test_empty_string_operator(self):
        with pytest.raises(InvalidOperatorError):
            calculate(1.0, "", 2.0)

    def test_stores_operator_attribute(self):
        with pytest.raises(InvalidOperatorError) as exc_info:
            calculate(1.0, "^", 2.0)
        assert exc_info.value.operator == "^"

    def test_error_message_contains_operator(self):
        with pytest.raises(InvalidOperatorError, match=r"\^"):
            calculate(1.0, "^", 2.0)


# ---------------------------------------------------------------------------
# Boolean operands rejected at core layer
# ---------------------------------------------------------------------------


class TestBooleanOperands:
    def test_true_as_left_operand(self):
        with pytest.raises(InvalidOperandError):
            calculate(True, "+", 1.0)

    def test_false_as_left_operand(self):
        with pytest.raises(InvalidOperandError):
            calculate(False, "+", 1.0)

    def test_true_as_right_operand(self):
        with pytest.raises(InvalidOperandError):
            calculate(1.0, "+", True)

    def test_false_as_right_operand(self):
        with pytest.raises(InvalidOperandError):
            calculate(1.0, "*", False)

    def test_both_booleans(self):
        with pytest.raises(InvalidOperandError):
            calculate(True, "+", False)

    def test_error_message_uses_repr(self):
        # repr(True) == 'True', not '1' — confirms the message is accurate
        with pytest.raises(InvalidOperandError, match="True"):
            calculate(True, "+", 1.0)


# ---------------------------------------------------------------------------
# SUPPORTED_OPERATORS constant
# ---------------------------------------------------------------------------


def test_supported_operators_contains_all_four():
    assert SUPPORTED_OPERATORS == {"+", "-", "*", "/"}


def test_supported_operators_is_frozenset():
    assert isinstance(SUPPORTED_OPERATORS, frozenset)

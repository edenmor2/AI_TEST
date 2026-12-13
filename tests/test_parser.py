"""Unit tests for calculator.parser.parse."""

import pytest

from calculator.exceptions import InvalidOperandError
from calculator.parser import parse


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------


class TestValidInput:
    def test_integer_addition(self):
        a, op, b = parse("3 + 5")
        assert (a, op, b) == (3.0, "+", 5.0)

    def test_float_operands(self):
        a, op, b = parse("1.5 * 4.0")
        assert a == pytest.approx(1.5)
        assert op == "*"
        assert b == pytest.approx(4.0)

    def test_negative_left_operand(self):
        a, op, b = parse("-7 + 3")
        assert a == -7.0
        assert op == "+"
        assert b == 3.0

    def test_negative_right_operand(self):
        a, op, b = parse("10 - -4")
        assert a == 10.0
        assert op == "-"
        assert b == -4.0

    def test_both_negative(self):
        a, op, b = parse("-3.5 * -2")
        assert a == pytest.approx(-3.5)
        assert op == "*"
        assert b == -2.0

    def test_division(self):
        a, op, b = parse("9 / 3")
        assert (a, op, b) == (9.0, "/", 3.0)

    def test_zero_operands(self):
        a, op, b = parse("0 + 0")
        assert (a, op, b) == (0.0, "+", 0.0)

    def test_scientific_notation(self):
        a, op, b = parse("1e2 + 2e1")
        assert a == pytest.approx(100.0)
        assert b == pytest.approx(20.0)

    def test_extra_whitespace_is_ignored(self):
        # split() handles multiple spaces between tokens
        a, op, b = parse("  3   +   5  ")
        assert (a, op, b) == (3.0, "+", 5.0)

    def test_operands_returned_as_floats(self):
        a, op, b = parse("4 - 2")
        assert isinstance(a, float)
        assert isinstance(b, float)

    def test_operator_is_passed_through_unchanged(self):
        # Parser does not validate the operator — core does
        _, op, _ = parse("1 ^ 2")
        assert op == "^"


# ---------------------------------------------------------------------------
# Wrong token count
# ---------------------------------------------------------------------------


class TestWrongTokenCount:
    def test_empty_string(self):
        with pytest.raises(ValueError, match="0 token"):
            parse("")

    def test_only_whitespace(self):
        with pytest.raises(ValueError, match="0 token"):
            parse("   ")

    def test_single_number(self):
        with pytest.raises(ValueError, match="1 token"):
            parse("42")

    def test_two_tokens(self):
        with pytest.raises(ValueError, match="2 token"):
            parse("3 +")

    def test_four_tokens(self):
        with pytest.raises(ValueError, match="4 token"):
            parse("1 + 2 3")

    def test_error_message_echoes_input(self):
        with pytest.raises(ValueError, match="1 \\+"):
            parse("1 +")


# ---------------------------------------------------------------------------
# Non-numeric / boolean operands
# ---------------------------------------------------------------------------


class TestInvalidOperands:
    def test_alpha_left_operand(self):
        with pytest.raises(InvalidOperandError) as exc_info:
            parse("abc + 3")
        assert exc_info.value.token == "abc"

    def test_alpha_right_operand(self):
        with pytest.raises(InvalidOperandError) as exc_info:
            parse("3 + xyz")
        assert exc_info.value.token == "xyz"

    def test_bool_true_left(self):
        with pytest.raises(InvalidOperandError, match="True"):
            parse("True + 1")

    def test_bool_false_left(self):
        with pytest.raises(InvalidOperandError, match="False"):
            parse("False + 1")

    def test_bool_true_right(self):
        with pytest.raises(InvalidOperandError, match="True"):
            parse("1 + True")

    def test_bool_false_right(self):
        with pytest.raises(InvalidOperandError, match="False"):
            parse("1 * False")

    def test_bool_lowercase_true(self):
        with pytest.raises(InvalidOperandError, match="true"):
            parse("true + 1")

    def test_bool_lowercase_false(self):
        with pytest.raises(InvalidOperandError, match="false"):
            parse("1 / false")

    def test_error_stores_token(self):
        with pytest.raises(InvalidOperandError) as exc_info:
            parse("hello * 2")
        assert exc_info.value.token == "hello"

    def test_error_message_contains_token(self):
        with pytest.raises(InvalidOperandError, match="notanumber"):
            parse("1 + notanumber")

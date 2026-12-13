"""Unit tests for calculator.cli.run and _format_result."""

import pytest

from calculator.cli import run, _format_result


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _run(inputs: list[str], monkeypatch: pytest.MonkeyPatch) -> str:
    """Drive run() with a fixed sequence of inputs and return all stdout."""
    responses = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda _: next(responses))
    return None  # caller uses capsys.readouterr()


# ---------------------------------------------------------------------------
# Exit / quit commands
# ---------------------------------------------------------------------------


class TestExitCommands:
    def test_exit_lowercase(self, monkeypatch, capsys):
        monkeypatch.setattr("builtins.input", lambda _: "exit")
        run()
        assert "Goodbye." in capsys.readouterr().out

    def test_quit_lowercase(self, monkeypatch, capsys):
        monkeypatch.setattr("builtins.input", lambda _: "quit")
        run()
        assert "Goodbye." in capsys.readouterr().out

    def test_exit_uppercase(self, monkeypatch, capsys):
        monkeypatch.setattr("builtins.input", lambda _: "EXIT")
        run()
        assert "Goodbye." in capsys.readouterr().out

    def test_quit_uppercase(self, monkeypatch, capsys):
        monkeypatch.setattr("builtins.input", lambda _: "QUIT")
        run()
        assert "Goodbye." in capsys.readouterr().out

    def test_exit_mixed_case(self, monkeypatch, capsys):
        monkeypatch.setattr("builtins.input", lambda _: "Exit")
        run()
        assert "Goodbye." in capsys.readouterr().out

    def test_eof_exits_cleanly(self, monkeypatch, capsys):
        monkeypatch.setattr("builtins.input", lambda _: (_ for _ in ()).throw(EOFError))
        run()
        # Should complete without raising; stdout contains the welcome message
        out = capsys.readouterr().out
        assert "Calculator" in out


# ---------------------------------------------------------------------------
# Help command
# ---------------------------------------------------------------------------


class TestHelpCommand:
    def test_help_lowercase(self, monkeypatch, capsys):
        responses = iter(["help", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "+" in out
        assert "exit" in out.lower()

    def test_help_uppercase(self, monkeypatch, capsys):
        responses = iter(["HELP", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "+" in out

    def test_help_mixed_case(self, monkeypatch, capsys):
        responses = iter(["HeLp", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "+" in out

    def test_help_does_not_exit(self, monkeypatch, capsys):
        # After 'help' the loop must continue; 'exit' terminates it normally
        responses = iter(["help", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "Goodbye." in capsys.readouterr().out


# ---------------------------------------------------------------------------
# Arithmetic — correct results printed
# ---------------------------------------------------------------------------


class TestArithmeticOutput:
    def test_addition(self, monkeypatch, capsys):
        responses = iter(["3 + 5", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "8" in capsys.readouterr().out

    def test_subtraction(self, monkeypatch, capsys):
        responses = iter(["10 - 4", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "6" in capsys.readouterr().out

    def test_multiplication(self, monkeypatch, capsys):
        responses = iter(["3 * 7", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "21" in capsys.readouterr().out

    def test_division_exact(self, monkeypatch, capsys):
        responses = iter(["9 / 3", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "3" in capsys.readouterr().out

    def test_division_fractional(self, monkeypatch, capsys):
        responses = iter(["10 / 4", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "2.5" in capsys.readouterr().out

    def test_negative_operand(self, monkeypatch, capsys):
        responses = iter(["-3 + 10", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "7" in capsys.readouterr().out

    def test_float_operands(self, monkeypatch, capsys):
        responses = iter(["1.5 * 2", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "3" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# Error handling — messages printed, loop continues
# ---------------------------------------------------------------------------


class TestErrorHandling:
    def test_division_by_zero_prints_error(self, monkeypatch, capsys):
        responses = iter(["1 / 0", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "Error" in out
        assert "zero" in out.lower()

    def test_invalid_operator_prints_error(self, monkeypatch, capsys):
        responses = iter(["2 ^ 3", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "Error" in out
        assert "^" in out

    def test_non_numeric_operand_prints_error(self, monkeypatch, capsys):
        responses = iter(["abc + 3", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "Error" in out
        assert "abc" in out

    def test_boolean_operand_prints_error(self, monkeypatch, capsys):
        responses = iter(["True + 1", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "Error" in out
        assert "True" in out

    def test_wrong_token_count_prints_error(self, monkeypatch, capsys):
        responses = iter(["1 +", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "Error" in out

    def test_loop_continues_after_error(self, monkeypatch, capsys):
        # An error on the first input must not terminate the REPL
        responses = iter(["1 / 0", "2 + 2", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        out = capsys.readouterr().out
        assert "Error" in out
        assert "4" in out
        assert "Goodbye." in out

    def test_blank_line_ignored(self, monkeypatch, capsys):
        responses = iter(["", "   ", "3 + 3", "exit"])
        monkeypatch.setattr("builtins.input", lambda _: next(responses))
        run()
        assert "6" in capsys.readouterr().out


# ---------------------------------------------------------------------------
# _format_result
# ---------------------------------------------------------------------------


class TestFormatResult:
    def test_whole_number_drops_decimal(self):
        assert _format_result(8.0) == "8"

    def test_fractional_number_kept(self):
        assert _format_result(2.5) == "2.5"

    def test_negative_whole_number(self):
        assert _format_result(-4.0) == "-4"

    def test_negative_fractional(self):
        assert _format_result(-3.5) == "-3.5"

    def test_zero(self):
        assert _format_result(0.0) == "0"

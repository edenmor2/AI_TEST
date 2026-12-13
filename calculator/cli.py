"""
Interactive REPL loop for the CLI calculator.

Supported meta-commands (case-insensitive):
  exit / quit  — end the session
  help         — print usage instructions
"""

from calculator.core import calculate
from calculator.exceptions import CalcError
from calculator.parser import parse

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

_PROMPT = "calc> "

_HELP_TEXT = """\
CLI Calculator — supported operations: +  -  *  /

Usage:
  <number> <operator> <number>    evaluate an expression
  help                            show this message
  exit | quit                     end the session

Examples:
  calc> 3 + 5
  8.0
  calc> 10 / 4
  2.5
  calc> 7.2 * 3
  21.6\
"""

_EXIT_COMMANDS: frozenset[str] = frozenset({"exit", "quit"})


# ---------------------------------------------------------------------------
# Public entry point
# ---------------------------------------------------------------------------


def run() -> None:
    """Start the interactive calculator REPL.

    Loops until the user types 'exit' or 'quit' (case-insensitive) or sends
    an EOF signal (Ctrl-D on Unix, Ctrl-Z on Windows).
    """
    print("CLI Calculator  |  type 'help' for usage, 'exit' to quit\n")

    while True:
        try:
            line = input(_PROMPT)
        except EOFError:
            # Ctrl-D / Ctrl-Z — exit cleanly without a traceback
            print()
            break

        stripped = line.strip()

        if not stripped:
            continue

        command = stripped.lower()

        if command in _EXIT_COMMANDS:
            print("Goodbye.")
            break

        if command == "help":
            print(_HELP_TEXT)
            continue

        try:
            a, operator, b = parse(stripped)
            result = calculate(a, operator, b)
            print(_format_result(result))
        except ValueError as exc:
            # Raised by parser for wrong token count — not a CalcError
            print(f"Error: {exc}")
        except CalcError as exc:
            print(f"Error: {exc}")


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _format_result(value: float) -> str:
    """Return a clean string representation of a float result.

    Drops the trailing '.0' for whole numbers so '8.0' prints as '8',
    but preserves decimal places for fractional results (e.g. '2.5').
    """
    return str(int(value)) if value == int(value) else str(value)
#STOP
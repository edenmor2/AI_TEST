# Design

## Module layout

```
calculator/
├── __init__.py
├── core.py          # pure arithmetic — add, subtract, multiply, divide
├── parser.py        # tokenises and validates a raw input string
├── exceptions.py    # DivisionByZeroError, InvalidOperatorError, InvalidOperandError
└── cli.py           # REPL loop, prints results and errors, handles exit
tests/
├── test_core.py
├── test_parser.py
└── test_cli.py
main.py              # entry point: calls cli.run()
```

## Data flow

```
user input (str)
  → parser.parse(line) → (operand_a: float, operator: str, operand_b: float)
  → core.calculate(a, op, b) → result: float
  → cli prints result
  on any custom exception → cli prints error message, loops again
```

## Module responsibilities

### exceptions.py
Defines three exception classes, all subclassing `CalcError(Exception)`:
- `InvalidOperandError` — raised when a token cannot be cast to float
- `InvalidOperatorError` — raised when the operator is not in `{+, -, *, /}`
- `DivisionByZeroError` — raised when dividing by zero

### core.py
- `calculate(a: float, op: str, b: float) -> float`
- Raises `InvalidOperatorError` or `DivisionByZeroError` as needed
- No I/O, no state — pure functions only

### parser.py
- `parse(line: str) -> tuple[float, str, float]`
- Splits on whitespace, expects exactly 3 tokens
- Casts operands to float (raises `InvalidOperandError` on failure)
- Returns `(a, operator_string, b)` — operator validation is left to `core`

### cli.py
- `run()` starts the REPL
- Prints a prompt, reads a line, delegates to parser then core
- Catches all `CalcError` subclasses and prints their message
- Breaks on `exit` / `quit`

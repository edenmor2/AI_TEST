# CLI Calculator

A small interactive calculator that runs in the terminal, supporting addition, subtraction, multiplication, and division. Built with Python 3.10+, no runtime dependencies.

---

## Features

- Interactive REPL with a `calc>` prompt
- Supports `+`, `-`, `*`, `/` on any two numbers (integers, floats, negatives)
- Rejects invalid input with clear error messages — division by zero, unknown operators, non-numeric operands, and boolean values — without crashing the loop
- Built-in `help` command and clean exit via `exit` / `quit` or Ctrl-D

---

## Project structure

```
├── main.py                  # Entry point
├── requirements-dev.txt     # Dev dependencies (pytest)
├── calculator/
│   ├── __init__.py          # Public re-exports
│   ├── core.py              # Pure arithmetic logic
│   ├── parser.py            # Tokenises and validates raw input
│   ├── exceptions.py        # CalcError hierarchy
│   └── cli.py               # REPL loop
└── tests/
    ├── test_core.py         # 38 tests — arithmetic, errors, booleans
    ├── test_parser.py       # 27 tests — valid input, token count, bad operands
    └── test_cli.py          # 31 tests — commands, output, error recovery
```

The four calculator modules have non-overlapping responsibilities: `parser` handles input shape and type conversion, `core` handles arithmetic and operator validation, `exceptions` defines the error hierarchy, and `cli` owns all I/O. None of them know about each other except through that one-way call chain.

---

## Setup

Requires Python 3.10 or later.

```bash
# Install dev dependencies (pytest)
pip install -r requirements-dev.txt
```

No virtual environment is strictly required, but one is recommended:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements-dev.txt
```

---

## Run

```bash
python main.py
```

```
CLI Calculator  |  type 'help' for usage, 'exit' to quit

calc> 3 + 5
8
calc> 10 / 4
2.5
calc> -7 * 3
-21
calc> 1 / 0
Error: Division by zero is not allowed.
calc> help

CLI Calculator — supported operations: +  -  *  /

Usage:
  <number> <operator> <number>    evaluate an expression
  help                            show this message
  exit | quit                     end the session
...
calc> exit
Goodbye.
```

---

## Tests

```bash
pytest -v
```

96 tests across the three test modules, covering the happy path for every operator, all custom exceptions, edge cases (negatives, floats, scientific notation, `0/0`), boolean rejection at both the parser and core layers, and every CLI command including uppercase variants.

---

## Built with Kiro

This project was built entirely through conversation with [Kiro](https://kiro.dev), an agentic AI assistant from AWS.

The process followed a spec-first workflow. Before any code was written, Kiro created `.kiro/specs/` with three short documents: `requirements.md` (what the program must do), `design.md` (module layout and data flow), and `tasks.md` (a numbered checklist). Each coding session addressed a specific slice of the task list, keeping changes small and reviewable.

Kiro proposed the architecture — separating core logic, input parsing, exceptions, and the CLI loop into distinct modules — explained the trade-offs (for example, why boolean rejection belongs in both `parser.py` and `core.py`), wrote the implementation, and generated a 96-test pytest suite targeting the behaviour of each layer independently. Tasks were checked off in `tasks.md` as they were verified, finishing with a manual smoke test.

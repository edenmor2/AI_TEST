# Tasks

## 1 — Scaffold
- [x] Create `calculator/` package and `tests/` directory
- [x] Add `main.py` entry point
- [x] Add `requirements-dev.txt` with `pytest`

## 2 — exceptions.py
- [x] Define `CalcError` base class
- [x] Define `InvalidOperandError`, `InvalidOperatorError`, `DivisionByZeroError`

## 3 — core.py
- [x] Implement `calculate(a, op, b)` for all four operators
- [x] Raise `InvalidOperatorError` for unknown operators
- [x] Raise `DivisionByZeroError` when `b == 0` and `op == '/'`

## 4 — parser.py
- [x] Implement `parse(line)` — split, validate token count, cast operands
- [x] Raise `InvalidOperandError` on bad operands

## 5 — cli.py
- [x] Implement `run()` REPL loop with prompt
- [x] Handle `exit` / `quit` cleanly
- [x] Catch and display all `CalcError` subclasses without crashing

## 6 — Tests
- [x] `test_core.py` — happy path for each operator, division by zero, bad operator
- [x] `test_parser.py` — valid input, wrong token count, non-numeric operand
- [x] `test_cli.py` — simulate input sequences via `monkeypatch` / `capsys`

## 7 — Validation
- [x] `pytest` passes with no failures
- [x] Manual smoke test of the REPL

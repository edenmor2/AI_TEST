# Requirements

## Functional
- Accept two operands and one operator per expression (e.g. `3 + 5`, `10 / 2`)
- Support operators: `+`, `-`, `*`, `/`
- Reject division by zero with a clear error message, not a crash
- Reject unrecognised operators with a clear error message
- Reject non-numeric operands with a clear error message
- Run as an interactive REPL loop until the user types `exit` or `quit`
- Accept expressions as a single line of whitespace-separated tokens

## Non-functional
- Python 3.10+, no third-party runtime dependencies
- pytest for all unit tests (dev dependency only)
- Modules stay under ~100 lines each for readability
- Exit code 0 on clean quit, non-zero on unhandled error

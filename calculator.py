"""A simple command-line calculator.

Usage:
    python calculator.py                 # interactive mode
    python calculator.py 2 + 3           # one-shot mode

Supported operators: + - * / % ** (power)
"""

import sys

def multiply(a, b):
    """Return the product of a and b."""
    return a * b


OPERATORS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": multiply,
    "x": multiply,
    "/": lambda a, b: a / b,
    "%": lambda a, b: a % b,
    "**": lambda a, b: a ** b,
}


def calculate(a, operator, b):
    """Apply the operator to two numbers and return the result."""
    if operator not in OPERATORS:
        raise ValueError(f"Unsupported operator: {operator!r}")
    if operator in ("/", "%") and b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return OPERATORS[operator](a, b)


def parse_expression(tokens):
    """Parse tokens like ['2', '+', '3'] into (2.0, '+', 3.0)."""
    if len(tokens) != 3:
        raise ValueError("Expected an expression like: <number> <operator> <number>")
    a_str, operator, b_str = tokens
    try:
        a, b = float(a_str), float(b_str)
    except ValueError:
        raise ValueError("Both operands must be numbers") from None
    return a, operator, b


def format_result(value):
    """Render whole numbers without a trailing .0 (e.g. 5 instead of 5.0)."""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def run_interactive():
    print("Simple Calculator (type 'q' to quit)")
    print("Enter expressions like: 2 + 3")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if line.lower() in ("q", "quit", "exit"):
            break
        if not line:
            continue
        try:
            a, op, b = parse_expression(line.split())
            print(format_result(calculate(a, op, b)))
        except (ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        run_interactive()
        return 0
    try:
        a, op, b = parse_expression(argv)
        print(format_result(calculate(a, op, b)))
        return 0
    except (ValueError, ZeroDivisionError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

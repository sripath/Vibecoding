# Calculator App

A simple Python command-line calculator.

## Requirements

- Python 3.8+

## Usage

Interactive mode:

```
python calculator.py
```

Then enter expressions like `2 + 3` (type `q` to quit).

One-shot mode:

```
python calculator.py 2 + 3
python calculator.py 10 / 4
python calculator.py 2 ** 8
```

> Note: in most shells `*` must be quoted, e.g. `python calculator.py 6 "*" 7`,
> or use `x` instead: `python calculator.py 6 x 7`.

Supported operators: `+`, `-`, `*` (or `x`), `/`, `%`, `**`

## The `multiply()` function

[`calculator.py`](./calculator.py) exposes a named `multiply()` function that
powers the `*` and `x` operators:

```python
def multiply(a, b):
    """Return the product of a and b."""
    return a * b
```

### Usage

```python
from calculator import multiply

multiply(6, 7)      # 42
multiply(3, 4.5)    # 13.5
multiply(-2, 8)     # -16
```

| Parameter | Type        | Description       |
|-----------|-------------|-------------------|
| `a`       | int / float | First factor      |
| `b`       | int / float | Second factor     |

**Returns:** the product `a * b` (int or float, following Python numeric rules).

### Demo

Run the included demo script to see it in action:

```
python main.py
```

## Running tests

```
python -m unittest -v
```

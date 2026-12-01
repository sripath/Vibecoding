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

## Running tests

```
python -m unittest -v
```

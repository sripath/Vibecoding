"""Demonstrates the multiply() function from calculator.py."""

from calculator import multiply


def main():
    print("Demonstrating multiply() from calculator.py\n")

    examples = [
        (6, 7),
        (3, 4.5),
        (-2, 8),
        (0, 123),
        (2.5, 2.5),
    ]

    for a, b in examples:
        print(f"multiply({a}, {b}) = {multiply(a, b)}")

    # Multiply a whole list of numbers together using multiply()
    numbers = [2, 3, 4]
    product = 1
    for n in numbers:
        product = multiply(product, n)
    print(f"\nProduct of {numbers} = {product}")


if __name__ == "__main__":
    main()

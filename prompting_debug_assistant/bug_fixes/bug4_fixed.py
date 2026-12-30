"""Calculate the total of two whole-number prices.

The example supplies each price as text, as a form field would.
"""


def add_prices(first_price: str, second_price: str) -> int:
    total = int(first_price) + int(second_price)
    return total


def main() -> None:
    first_price = "7"
    second_price = "8"

    total = add_prices(first_price, second_price)
    print(total)

    another_total = add_prices("12", "3")
    print(another_total)


if __name__ == "__main__":
    main()

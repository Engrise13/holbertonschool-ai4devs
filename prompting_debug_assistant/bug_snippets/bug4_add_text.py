def add_prices(first_price: str, second_price: str) -> int:
    total = first_price + second_price
    return total


def main() -> None:
    first_price = "7"
    second_price = "8"
    print(add_prices(first_price, second_price))


if __name__ == "__main__":
    main()

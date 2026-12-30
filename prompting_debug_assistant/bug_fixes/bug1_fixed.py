"""Check whether an integer is even.

An even number leaves a remainder of zero when divided by two.
"""


def is_even(number: int) -> bool:
    if number % 2 == 0:  # noqa
        return True
    return False


def main() -> None:
    even_number = 4
    odd_number = 5

    even_result = is_even(even_number)
    print(even_result)
    print(is_even(odd_number))


if __name__ == "__main__":
    main()

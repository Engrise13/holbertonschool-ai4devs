"""Find the largest integer in a non-empty list.

The first item provides the starting value for the comparison.
"""


def largest_number(numbers: list[int]) -> int:
    largest = numbers[0]
    for number in numbers:
        if number > largest:  # noqa
            largest = number
    return largest


def main() -> None:
    numbers = [3, 8, 2]
    largest = largest_number(numbers)
    print(largest)


if __name__ == "__main__":
    main()

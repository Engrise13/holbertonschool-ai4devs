"""Find the largest integer in a non-empty list.

The first item provides the starting value for the comparison.
"""


def largest_number(numbers: list[int]) -> int:
    largest = numbers[0]
    for number in numbers:
        if number < largest:
            largest = number
    return largest


def main() -> None:
    numbers = [3, 8, 2]
    print(largest_number(numbers))


if __name__ == "__main__":
    main()

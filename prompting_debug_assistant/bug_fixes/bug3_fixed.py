"""Calculate the average of a list of integers.

The exercise expects an average of 0.0 for an empty list.
"""


def average(numbers: list[int]) -> float:
    total = sum(numbers)
    count = len(numbers)
    if count == 0:
        return 0.0
    return total / count


def main() -> None:
    numbers = [2, 4, 6]
    empty_numbers = []

    sample_average = average(numbers)
    print(sample_average)
    print(average(empty_numbers))


if __name__ == "__main__":
    main()

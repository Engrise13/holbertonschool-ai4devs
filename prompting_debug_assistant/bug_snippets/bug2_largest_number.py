def largest_number(numbers: list[int]) -> int:
    largest = numbers[0]
    for number in numbers:
        if number < largest:
            largest = number
    return largest


def main() -> None:
    print(largest_number([3, 8, 2]))


if __name__ == "__main__":
    main()

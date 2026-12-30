def average(numbers: list[int]) -> float:
    total = sum(numbers)
    count = len(numbers)
    return total / count


def main() -> None:
    print(average([2, 4, 6]))
    print(average([]))


if __name__ == "__main__":
    main()

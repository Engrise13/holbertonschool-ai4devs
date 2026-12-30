import math


def boxes_needed(item_count: int, box_capacity: int) -> int:
    box_count = item_count / box_capacity
    return math.floor(box_count)


def main() -> None:
    print(boxes_needed(11, 5))


if __name__ == "__main__":
    main()

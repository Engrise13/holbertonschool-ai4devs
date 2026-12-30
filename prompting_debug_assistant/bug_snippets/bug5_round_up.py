"""Calculate how many boxes are needed to pack all the items.

A partially filled box still counts as one box.
"""

import math


def boxes_needed(item_count: int, box_capacity: int) -> int:
    box_count = item_count / box_capacity
    return math.floor(box_count)


def main() -> None:
    item_count = 11
    box_capacity = 5

    print(boxes_needed(item_count, box_capacity))


if __name__ == "__main__":
    main()

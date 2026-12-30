#include <stdio.h>

// a partially filled box still counts as one box
int boxes_needed(int item_count, int box_capacity)
{
    int box_count = item_count / box_capacity;
    return box_count;
}

int main(void)
{
    int item_count = 11;
    int box_capacity = 5;
    int required_boxes = boxes_needed(item_count, box_capacity);
    printf("%d\n", required_boxes);

    int exact_item_count = 10;
    int exact_boxes = boxes_needed(exact_item_count, box_capacity);
    printf("%d\n", exact_boxes);

    return 0;
}

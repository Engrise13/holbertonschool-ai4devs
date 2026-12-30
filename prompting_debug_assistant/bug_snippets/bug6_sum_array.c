#include <stdio.h>

int main(void)
{
    int numbers[] = {2, 4, 6};
    int total = 0;

    for (int index = 0; index < 2; index++) {
        total += numbers[index];
    }

    printf("%d\n", total);
    return 0;
}

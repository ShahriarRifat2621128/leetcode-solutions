#include <stdlib.h>
#include <math.h>

int* constructRectangle(int area, int* returnSize) {
    int w = (int)sqrt(area);
    while (area % w != 0) w--;
    int* res = (int*)malloc(2 * sizeof(int));
    res[0] = area / w;
    res[1] = w;
    *returnSize = 2;
    return res;
}

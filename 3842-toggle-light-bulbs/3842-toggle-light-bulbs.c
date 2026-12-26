/**
 * Note: The returned array must be malloced, assume caller calls free().
 */
int* toggleLightBulbs(int* bulbs, int bulbsSize, int* returnSize) {
    int on[101] = {0};
    for (int i = 0; i < bulbsSize; i++) {
        on[bulbs[i]] ^= 1;
    }
    int* result = (int*)malloc(100 * sizeof(int));
    int count = 0;
    for (int i = 1; i <= 100; i++) {
        if (on[i]) {
            result[count++] = i;
        }
    }
    *returnSize = count;
    return result;
}

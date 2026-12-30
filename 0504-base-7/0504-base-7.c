#include <stdlib.h>

char* convertToBase7(int num) {
    if (num == 0) {
        char* res = (char*)malloc(2 * sizeof(char));
        res[0] = '0';
        res[1] = '\0';
        return res;
    }
    int neg = num < 0;
    long n = neg ? -(long)num : num;
    char buf[32];
    int idx = 31;
    buf[idx--] = '\0';
    while (n > 0) {
        buf[idx--] = '0' + (n % 7);
        n /= 7;
    }
    if (neg) buf[idx--] = '-';
    char* res = (char*)malloc((31 - idx) * sizeof(char));
    int i = 0;
    for (int j = idx + 1; j < 32; j++) res[i++] = buf[j];
    return res;
}

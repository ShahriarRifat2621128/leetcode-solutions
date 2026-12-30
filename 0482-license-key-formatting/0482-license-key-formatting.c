#include <stdlib.h>
#include <string.h>
#include <ctype.h>

char* licenseKeyFormatting(char* s, int k) {
    int n = strlen(s);
    char* res = (char*)malloc((2 * n + 2) * sizeof(char));
    int idx = 2 * n + 1;
    res[idx--] = '\0';
    int count = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (s[i] == '-') continue;
        if (count == k) {
            res[idx--] = '-';
            count = 0;
        }
        res[idx--] = toupper((unsigned char)s[i]);
        count++;
    }
    return res + idx + 1;
}

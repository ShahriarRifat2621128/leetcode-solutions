#include <stdlib.h>
#include <string.h>
#include <ctype.h>

char** findWords(char** words, int wordsSize, int* returnSize) {
    char* rows[3] = {"qwertyuiop", "asdfghjkl", "zxcvbnm"};
    char** res = (char**)malloc(wordsSize * sizeof(char*));
    *returnSize = 0;
    for (int i = 0; i < wordsSize; i++) {
        int row = -1;
        int ok = 1;
        for (int j = 0; words[i][j]; j++) {
            char c = tolower((unsigned char)words[i][j]);
            int r = strchr(rows[0], c) ? 0 : (strchr(rows[1], c) ? 1 : 2);
            if (row == -1) row = r;
            else if (row != r) { ok = 0; break; }
        }
        if (ok) res[(*returnSize)++] = words[i];
    }
    return res;
}

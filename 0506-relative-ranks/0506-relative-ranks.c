#include <stdlib.h>
#include <stdio.h>
#include <string.h>

char** findRelativeRanks(int* score, int scoreSize, int* returnSize) {
    char** res = (char**)malloc(scoreSize * sizeof(char*));
    *returnSize = scoreSize;
    for (int i = 0; i < scoreSize; i++) {
        int rank = 1;
        for (int j = 0; j < scoreSize; j++) {
            if (score[j] > score[i]) rank++;
        }
        res[i] = (char*)malloc(20 * sizeof(char));
        if (rank == 1) strcpy(res[i], "Gold Medal");
        else if (rank == 2) strcpy(res[i], "Silver Medal");
        else if (rank == 3) strcpy(res[i], "Bronze Medal");
        else sprintf(res[i], "%d", rank);
    }
    return res;
}

#include <stdlib.h>
#include <string.h>
int maxProfit(int n, int** edges, int edgesSize, int* edgesColSize, int* score, int scoreSize) {
    (void)edgesColSize; (void)scoreSize;
    int need[22] = {0};
    for (int i = 0; i < edgesSize; i++) need[edges[i][1]] |= 1 << edges[i][0];
    int total = 1 << n;
    int* dp = (int*)malloc(sizeof(int) * total);
    for (int i = 0; i < total; i++) dp[i] = -1;
    dp[0] = 0;
    for (int mask = 0; mask < total; mask++) {
if (dp[mask] < 0) continue;
        int pos = __builtin_popcount((unsigned)mask) + 1;
        for (int v = 0; v < n; v++) {
if (mask & (1 << v)) continue;
            if ((mask & need[v]) != need[v]) continue;
            int nmask = mask | (1 << v);
            int val = dp[mask] + score[v] * pos;
            if (val > dp[nmask]) dp[nmask] = val;
        }
    }
    int ans = dp[total - 1];
    free(dp);
    return ans;
}

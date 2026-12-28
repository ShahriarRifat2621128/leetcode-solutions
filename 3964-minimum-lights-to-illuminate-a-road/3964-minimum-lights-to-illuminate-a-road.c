int minLights(int* lights, int lightsSize) {
    int n = lightsSize;
    int* diff = (int*)calloc(n + 1, sizeof(int));
    for (int i = 0; i < n; i++) {
        if (lights[i] > 0) {
            int l = i - lights[i]; if (l < 0) l = 0;
            int r = i + lights[i]; if (r > n - 1) r = n - 1;
            diff[l]++; diff[r + 1]--;
        }
    }
    int cur = 0, ans = 0, i = 0;
    int* vis = (int*)malloc(n * sizeof(int));
    for (int k = 0; k < n; k++) { cur += diff[k]; vis[k] = cur > 0; }
    while (i < n) {
        if (vis[i]) { i++; }
        else { ans++; i += 3; }
    }
    free(diff); free(vis);
    return ans;
}

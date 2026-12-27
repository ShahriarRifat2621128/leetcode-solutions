char* longestCommonPrefix(char** strs, int strsSize) {
    if (strsSize == 0) return "";
    int len = 0;
    while (strs[0][len]) {
        char c = strs[0][len];
        for (int i = 1; i < strsSize; i++) {
            if (strs[i][len] != c) goto done;
        }
        len++;
    }
    done:;
    char* ans = (char*)malloc(len + 1);
    for (int i = 0; i < len; i++) ans[i] = strs[0][i];
    ans[len] = '\0';
    return ans;
}

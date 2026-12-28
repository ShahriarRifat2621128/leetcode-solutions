char* reverseVowels(char* s) {
    int i = 0, j = strlen(s) - 1;
    while (i < j) {
        while (i < j && !strchr("aeiouAEIOU", s[i])) i++;
        while (i < j && !strchr("aeiouAEIOU", s[j])) j--;
        char tmp = s[i]; s[i] = s[j]; s[j] = tmp;
        i++; j--;
    }
    return s;
}

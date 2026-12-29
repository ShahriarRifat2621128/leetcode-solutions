int arrangeCoins(int n) {
    long long lo = 0, hi = n;
    while (lo <= hi) {
long long mid = lo + (hi - lo) / 2;
        long long cur = mid * (mid + 1) / 2;
        if (cur == n) return (int)mid;
        if (cur < n) lo = mid + 1;
        else hi = mid - 1;
    }
    return (int)hi;
}

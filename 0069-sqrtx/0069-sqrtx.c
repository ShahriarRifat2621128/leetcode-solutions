int mySqrt(int x) {
    long long lo = 0, hi = x;
    while (lo <= hi) {
        long long mid = lo + (hi - lo) / 2;
        long long sq = mid * mid;
        if (sq == x) return (int)mid;
        if (sq < x) lo = mid + 1;
        else hi = mid - 1;
    }
    return (int)hi;
}

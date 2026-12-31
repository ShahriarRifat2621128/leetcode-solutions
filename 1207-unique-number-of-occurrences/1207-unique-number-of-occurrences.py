import collections
class Solution:
    def uniqueOccurrences(self, arr):
        v=list(collections.Counter(arr).values())
        return len(v)==len(set(v))
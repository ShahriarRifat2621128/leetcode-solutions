import collections
class Solution:
    def equalPairs(self, grid):
        c=collections.Counter(map(tuple,grid))
        return sum(c[col] for col in zip(*grid))
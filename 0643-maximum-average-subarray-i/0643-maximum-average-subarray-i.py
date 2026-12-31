import itertools
class Solution:
    def findMaxAverage(self, nums, k):
        p=[0]+list(itertools.accumulate(nums))
        return max(p[i+k]-p[i] for i in range(len(nums)-k+1))/k
import itertools
class Solution:
    def pivotIndex(self, nums):
        p=[0]+list(itertools.accumulate(nums))
        return next((i for i in range(len(nums)) if p[i]==p[-1]-p[i+1]),-1)
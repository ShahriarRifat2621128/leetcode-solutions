import itertools, operator
class Solution:
    def productExceptSelf(self, nums):
        pre=list(itertools.accumulate(nums,operator.mul,initial=1))
        suf=list(itertools.accumulate(nums[::-1],operator.mul,initial=1))[::-1]
        return [pre[i]*suf[i+1] for i in range(len(nums)) ]
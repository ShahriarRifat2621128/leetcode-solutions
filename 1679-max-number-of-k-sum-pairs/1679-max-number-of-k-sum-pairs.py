import collections
class Solution:
    def maxOperations(self, nums, k):
        c=collections.Counter(nums)
        return sum(min(v,c[k-x]) if x*2!=k else v//2 for x,v in c.items())//2 if k%2 else sum(min(v,c[k-x]) if x*2!=k else v for x,v in c.items())//2
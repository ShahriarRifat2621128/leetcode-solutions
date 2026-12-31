class Solution:
    def longestSubarray(self, nums):
        l=k=0
        for x in nums:
            k+=x==0
            if k>1: k-=nums[l]==0; l+=1
        return len(nums)-l-1
class Solution:
    def longestOnes(self, nums, k):
        l=0
        for x in nums:
            k-=x==0
            if k<0: k+=nums[l]==0; l+=1
        return len(nums)-l
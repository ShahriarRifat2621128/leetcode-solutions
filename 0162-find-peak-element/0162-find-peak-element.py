class Solution:
    def findPeakElement(self, nums):
        lo,hi=0,len(nums)-1
        while lo<hi:
            mid=(lo+hi)//2
            lo,hi=(mid+1,hi) if nums[mid]<nums[mid+1] else (lo,mid)
        return lo
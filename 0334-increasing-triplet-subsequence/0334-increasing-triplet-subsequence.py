class Solution:
    def increasingTriplet(self, nums):
        a=b=float('inf')
        for x in nums:
            if x>b: return True
            a,b=(x,b) if x<=a else (a,x)
        return False
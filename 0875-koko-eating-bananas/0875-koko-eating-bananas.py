class Solution:
    def minEatingSpeed(self, piles, h):
        lo,hi=1,max(piles)
        while lo<hi:
            mid=(lo+hi)//2
            lo,hi=(lo,mid) if sum((p+mid-1)//mid for p in piles)<=h else (mid+1,hi)
        return lo
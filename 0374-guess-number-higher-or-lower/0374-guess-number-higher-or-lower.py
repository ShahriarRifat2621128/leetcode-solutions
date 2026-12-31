class Solution:
    def guessNumber(self, n):
        lo,hi=1,n
        while lo<=hi:
            mid=(lo+hi)//2; r=guess(mid)
            if r==0: return mid
            lo,hi=(mid+1,hi) if r>0 else (lo,mid-1)
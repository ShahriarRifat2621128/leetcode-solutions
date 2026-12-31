class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        f=[0]+flowerbed+[0]
        for i in range(1,len(f)-1):
            if f[i-1:i+2]==[0,0,0]: f[i]=1; n-=1
        return n<=0
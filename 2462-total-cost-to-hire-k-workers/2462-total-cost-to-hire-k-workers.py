import heapq
class Solution:
    def totalCost(self, costs, k, candidates):
        n=len(costs); i,j=0,n-1; left=[]; right=[]; ans=0
        for _ in range(k):
            while len(left)<candidates and i<=j: heapq.heappush(left,(costs[i],i)); i+=1
            while len(right)<candidates and i<=j: heapq.heappush(right,(costs[j],j)); j-=1
            if right and (not left or right[0]<left[0]): ans+=heapq.heappop(right)[0]
            else: ans+=heapq.heappop(left)[0]
        return ans
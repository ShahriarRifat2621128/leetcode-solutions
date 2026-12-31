import heapq
class Solution:
    def maxScore(self, nums1, nums2, k):
        pairs=sorted(zip(nums2,nums1),reverse=True); heap=[]; s=ans=0
        for b,a in pairs:
            heapq.heappush(heap,a); s+=a
            if len(heap)>k: s-=heapq.heappop(heap)
            if len(heap)==k: ans=max(ans,s*b)
        return ans
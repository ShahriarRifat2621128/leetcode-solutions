class Solution:
    def maxLevelSum(self, root):
        sums=[]; level=[root]
        while level:
            sums.append(sum(r.val for r in level))
            level=[c for r in level for c in (r.left,r.right) if c]
        return sums.index(max(sums))+1
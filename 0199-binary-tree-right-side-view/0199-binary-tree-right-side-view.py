class Solution:
    def rightSideView(self, root):
        ans=[]; level=[root] if root else []
        while level:
            ans.append(level[-1].val)
            level=[c for r in level for c in (r.left,r.right) if c]
        return ans
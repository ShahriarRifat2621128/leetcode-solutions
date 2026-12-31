class Solution:
    def leafSimilar(self, root1, root2):
        f=lambda r: [] if not r else [r.val] if not r.left and not r.right else f(r.left)+f(r.right)
        return f(root1)==f(root2)
class Solution:
    def goodNodes(self, root):
        st,ans=[(root,-10**9)],0
        while st:
            r,m=st.pop()
            if r: ans+=r.val>=m; m=max(m,r.val); st+=[(r.left,m),(r.right,m)]
        return ans
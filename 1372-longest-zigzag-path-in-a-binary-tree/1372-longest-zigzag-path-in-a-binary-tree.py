class Solution:
    def longestZigZag(self, root):
        ans=0; st=[(root,0,0)]
        while st:
            r,l,ri=st.pop()
            if r: ans=max(ans,l,ri); st+=[(r.left,ri+1,0),(r.right,0,l+1)]
        return ans
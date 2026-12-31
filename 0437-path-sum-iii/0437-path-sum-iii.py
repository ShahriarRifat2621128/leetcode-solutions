import collections
class Solution:
    def pathSum(self, root, targetSum):
        cnt=collections.Counter({0:1}); ans=0; st=[(root,0,0)]
        while st:
            r,s,state=st.pop()
            if not r: continue
            if state: cnt[s]-=1; continue
            s+=r.val; ans+=cnt[s-targetSum]; cnt[s]+=1
            st+=[(r,s,1),(r.left,s,0),(r.right,s,0)]
        return ans
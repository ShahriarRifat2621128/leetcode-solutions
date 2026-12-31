class Solution:
    def lowestCommonAncestor(self, root, p, q):
        parent={root:None}; st=[root]
        while p not in parent or q not in parent:
            r=st.pop()
            for c in (r.left,r.right):
                if c: parent[c]=r; st.append(c)
        anc=set()
        while p: anc.add(p); p=parent[p]
        while q not in anc: q=parent[q]
        return q
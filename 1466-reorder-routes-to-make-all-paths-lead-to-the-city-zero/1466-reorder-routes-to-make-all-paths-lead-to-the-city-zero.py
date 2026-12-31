import collections
class Solution:
    def minReorder(self, n, connections):
        g=collections.defaultdict(list)
        for a,b in connections: g[a].append((b,1)); g[b].append((a,0))
        seen={0}; st=[0]; ans=0
        while st:
            u=st.pop()
            for v,w in g[u]:
                if v not in seen: seen.add(v); ans+=w; st.append(v)
        return ans
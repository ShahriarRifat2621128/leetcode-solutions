import collections
class Solution:
    def predictPartyVictory(self, senate):
        n=len(senate)
        r=collections.deque(i for i,c in enumerate(senate) if c=='R')
        d=collections.deque(i for i,c in enumerate(senate) if c=='D')
        while r and d:
            i,j=r.popleft(),d.popleft()
            r.append(i+n) if i<j else d.append(j+n)
        return 'Radiant' if r else 'Dire'
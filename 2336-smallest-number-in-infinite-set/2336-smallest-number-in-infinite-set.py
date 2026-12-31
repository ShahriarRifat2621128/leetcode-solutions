import heapq
class SmallestInfiniteSet:
    def __init__(self):
        self.cur=1; self.heap=[]; self.added=set()
    def popSmallest(self):
        if self.heap:
            x=heapq.heappop(self.heap); self.added.discard(x); return x
        self.cur+=1; return self.cur-1
    def addBack(self, num):
        if num<self.cur and num not in self.added: self.added.add(num); heapq.heappush(self.heap,num)
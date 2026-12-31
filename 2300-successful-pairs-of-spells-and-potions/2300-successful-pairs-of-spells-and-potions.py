import bisect
class Solution:
    def successfulPairs(self, spells, potions, success):
        potions.sort()
        return [len(potions)-bisect.bisect_left(potions,(success+s-1)//s) for s in spells]
import collections
class Solution:
    def closeStrings(self, word1, word2):
        a,b=collections.Counter(word1),collections.Counter(word2)
        return set(a)==set(b) and sorted(a.values())==sorted(b.values())
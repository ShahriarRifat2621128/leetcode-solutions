import itertools
class Solution:
    def maxVowels(self, s, k):
        p=[0]+list(itertools.accumulate(c in 'aeiou' for c in s))
        return max(p[i+k]-p[i] for i in range(len(s)-k+1))
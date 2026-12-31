import itertools
class Solution:
    def compress(self, chars):
        s=''.join(k+(str(n) if (n:=len(list(g)))>1 else '') for k,g in itertools.groupby(chars))
        chars[:len(s)]=list(s)
        return len(s)
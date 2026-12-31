import re
class Solution:
    def decodeString(self, s):
        while chr(91) in s:
            s=re.sub(r'(\d+)\x5b([a-z]*)\x5d',lambda m:int(m.group(1))*m.group(2),s)
        return s
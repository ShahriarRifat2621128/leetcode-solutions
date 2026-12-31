class Solution:
    def removeStars(self, s):
        st=[]
        for c in s:
            st.pop() if c=='*' else st.append(c)
        return ''.join(st)
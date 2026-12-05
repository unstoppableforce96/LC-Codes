class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for i in s:
            if not st:
                st.append(i)
            else:
                diff = abs(ord(i) - ord(st[-1]))
                if diff == 1 or diff == 25:
                    st.pop()
                else:
                    st.append(i)
        return ''.join(st)
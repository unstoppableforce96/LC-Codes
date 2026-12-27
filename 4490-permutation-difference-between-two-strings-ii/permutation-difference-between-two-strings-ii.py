class Solution:
    @staticmethod
    def get_diff(x: List[int], y: List[int]) -> int:
        diff = 0
        for i in range(len(x)):
            diff += abs(x[i] - y[i])
        return diff
    def findPermutationDifference(self, s: str, t: str) -> int:
        d = {}
        for i in range(len(s)):
            if s[i] in d:
                d[s[i]].append(i)
            else:
                d[s[i]] = [i]
        
        q = {}
        for i in range(len(t)):
            if t[i] in q:
                q[t[i]].append(i)
            else:
                q[t[i]] = [i]
        ans = 0
        for i in d.keys():
            ans += Solution.get_diff(d[i], q[i])
        return ans
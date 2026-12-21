class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        ans = 0
        c = Counter(word)
        for i in range(len(chars)):
            if chars[i] in c:
                ans += min(c[chars[i]], limits[i])
        return ans

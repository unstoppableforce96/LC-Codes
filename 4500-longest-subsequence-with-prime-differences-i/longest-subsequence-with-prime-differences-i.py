class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        if len(nums) == 2:
            return 1
        ans = 2
        prev_index = 0
        for i in range(2, len(nums)):
            fc = 0
            diff = i - prev_index
            for j in range(2, i):
                if diff % j == 0:
                    fc += 1
            if fc:
                prev_index = i
                ans += 1
        return ans
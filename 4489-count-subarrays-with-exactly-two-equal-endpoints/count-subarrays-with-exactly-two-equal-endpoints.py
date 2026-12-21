class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        c = Counter(nums)
        ans = 0
        for v in c.values():
            ans += v - 1
        return ans
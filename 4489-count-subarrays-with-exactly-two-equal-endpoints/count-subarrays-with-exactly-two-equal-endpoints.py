class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        s = set()
        ans = 0
        for i in nums:
            if i in s:
                ans += 1
            else:
                s.add(i)
        return ans
class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        ex_ratios = 0
        n = len(nums)
        for start in range(n):
            for end in range(start, n):
                mx = 0
                mn = 101
                for i in range(start, end + 1):
                    mx = max(mx, nums[i])
                    mn = min(mn, nums[i])
                ex_ratios += mx / mn
        return ex_ratios
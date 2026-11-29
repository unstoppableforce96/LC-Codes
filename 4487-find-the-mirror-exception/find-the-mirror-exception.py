class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            rev = int(str(i)[::-1])
            if rev not in nums:
                return i
        return -1
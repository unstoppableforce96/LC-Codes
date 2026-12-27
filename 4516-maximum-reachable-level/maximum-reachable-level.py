class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while t >= fastRate and x < 100:
            if x < 70:
                if t >= fastRate:
                    x += 1
                    t -= fastRate
                else:
                    break
            else:
                if t >= slowRate:
                    x += 1
                    t -= slowRate
                else:
                    break
        return x

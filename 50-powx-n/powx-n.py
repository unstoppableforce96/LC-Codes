class Solution:
    def myPow(self, x: float, n: int) -> float:
        ans = 1.0
        p = abs(n)

        while p > 0:
            if p % 2 == 1:
                ans *= x

            x *= x
            p //= 2

        return 1 / ans if n < 0 else ans
class Solution:
    def myPow(self, x: float, n: int) -> float:
        def helper(base: float, exp: int) -> float:
            if exp == 0:
                return 1.0
            
            half = helper(base, exp // 2)
            
            if exp % 2 == 0:
                return half * half
            else:
                return base * half * half

        if n < 0:
            return 1.0 / helper(x, -n)

        return helper(x, n)

class Solution:
    def myPow(self, x: float, n: int) -> float:
        m = abs(n)
        res = 1.0
        while m:
            if m & 1:
                res *= x
            x *= x
            m >>= 1
        return 1 / res if n < 0 else res
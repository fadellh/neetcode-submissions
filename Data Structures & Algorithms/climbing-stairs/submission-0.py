class Solution:
    def climbStairs(self, n: int) -> int:
        f = [0] * (n + 1)
        if len(f) > 1:
            f[1] = 1

        if len(f) > 2:
            f[2] = 2

        for i in range (3,n+1) :
            f[i] = f[i-2] + f[i-1]

        return f[n]
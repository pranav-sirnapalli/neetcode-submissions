class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        memo = {}
        def dp(i, j):
            if i == len(s) and j != len(t):
                return 0
            if i != len(s) and j == len(t):
                return 1
            if i == len(s) and j == len(t):
                return 1
            elif (i, j) in memo:
                return memo[i, j]

            else:
                if s[i] == t[j]:
                    take = dp(i+1, j+1)
                    skip = dp(i+1, j)
                    result = take + skip
                    memo[i, j] = result
                    return memo[i, j]
                else:
                    result = dp(i+1, j)
                    memo[i, j] = result
                    return memo[i, j]
        return dp(0, 0)

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}

        def dp(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            
            elif (i, j) in memo:
                return memo[i, j]
            
            elif text1[i] == text2[j]:
                memo[i, j] = 1 + dp(i+1, j+1)
                return memo[i, j]
            
            else:
                option1 = dp(i+1, j)
                option2 = dp(i, j+1)
                memo[i, j] = max(option1, option2)
                return memo[i, j]

        return dp(0, 0)
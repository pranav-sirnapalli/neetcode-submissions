class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}

        def dp(i, j):
            if i == len(word1):
                return len(word2) - j
            
            if j == len(word2):
                return len(word1) - i
            
            elif word1[i] == word2[j]:
                res = dp(i+1, j+1)
                memo[i, j] = res
                return memo[i, j]
            
            elif (i, j) in memo:
                return memo[i, j]
            
            else:
                insert = 1 + dp(i, j+1)
                delete = 1 + dp(i+1, j)
                replace = 1 + dp(i+1, j+1)
                res = min(insert, delete, replace)
                memo[i, j] = res
                return memo[i, j]

        return dp(0, 0)
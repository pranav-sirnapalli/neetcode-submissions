class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        memo = {}
           
        if len(s1) + len(s2) != len(s3):
            return False

        def dp(i, j):
            if i == len(s1) and j == len(s2):
                return True
            
            elif (i, j) in memo:
                return memo[i, j]
            
            else:
                k = i + j
                option1 = False
                option2 = False
                if i < len(s1) and s1[i] == s3[k]:
                    option1 = dp(i+1, j)
                
                if j < len(s2) and s2[j] == s3[k]:
                    option2 = dp(i, j+1)
                res = option1 or option2
                memo[i, j] = res
                return memo[i, j]

        return dp(0, 0)
        
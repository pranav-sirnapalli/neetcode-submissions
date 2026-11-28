class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        total = sum(nums) // 2
        memo = {}

        def dp(i, remaining):
            if remaining == 0:
                return True
            
            elif remaining < 0:
                return False
            
            elif i >= len(nums):
                if remaining == 0:
                    return True
                else:
                    return False
            elif (i, remaining) in memo:
                return memo[i, remaining]
            else:
                take = dp(i+1, remaining-nums[i])
                skip = dp(i+1, remaining)
                res = take or skip
                memo[i, remaining] = res
                return memo[i, remaining]
        return dp(0, total)
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}

        def dp(i, prev):
            if i == len(nums):
                return 0
            
            elif (i, prev) in memo:
                return memo[i, prev]
            
            else:
                skip = dp(i+1, prev)
                take = 0
                if prev == -1 or nums[i] > nums[prev]:
                    take = 1 + dp(i+1, i)
                result = max(skip, take)
                memo[i, prev] = result
                return memo[i, prev]

        return dp(0, -1)
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}

        def dp(i, current_sum):
            if i == len(nums):
                if current_sum == target:
                    return 1
                return 0
            
            elif (i, current_sum) in memo:
                return memo[(i, current_sum)]

            else:
                plus = dp(i+1, current_sum+nums[i])
                minus = dp(i+1, current_sum-nums[i])
                total_ways = plus + minus
                memo[(i, current_sum)] = total_ways
                return memo[(i, current_sum)]

        return dp(0, 0)
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {0:1}

        for num in nums:
            new_dp = {}

            for current_sum, ways in dp.items():
                plus = current_sum + num
                minus = current_sum - num

                new_dp[plus] = new_dp.get(plus, 0) + ways
                new_dp[minus] = new_dp.get(minus, 0) + ways
            
            dp = new_dp


        return dp.get(target, 0)
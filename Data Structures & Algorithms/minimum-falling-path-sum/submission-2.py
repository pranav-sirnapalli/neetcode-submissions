class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        dp = [[0] * cols for i in range(rows)]

        for c in range(cols):
            dp[rows-1][c] = matrix[rows-1][c]

        for r in range(rows-2, -1, -1):
            for c in range(0, cols):
                left = float("inf")
                down = float("inf")
                right = float("inf")
                if c - 1 >= 0:
                    left = dp[r+1][c-1]
                down = dp[r+1][c]
                if c + 1 < cols:
                    right = dp[r+1][c+1]

                dp[r][c] = matrix[r][c] + min(left, down, right)
        return min(dp[0])


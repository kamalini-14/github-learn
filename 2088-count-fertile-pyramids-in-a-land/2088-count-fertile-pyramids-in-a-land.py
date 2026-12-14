
class Solution:
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            dp = [[0] * n for _ in range(m)]
            total = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):

                    if grid[i][j] == 0:
                        continue

                    if i == m - 1 or j == 0 or j == n - 1:
                        dp[i][j] = 1
                    else:
                        if dp[i + 1][j] > 0:
                            dp[i][j] = 1 + min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            )
                        else:
                            dp[i][j] = 1

                    total += dp[i][j] - 1

            return total

        upright = count(grid)
        inverse = count(grid[::-1])

        return upright + inverse

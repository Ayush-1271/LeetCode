class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_one_direction(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            dp = [row[:] for row in mat]
            total = 0

            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if dp[i][j]:
                        dp[i][j] = 1 + min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1],
                        )
                        total += dp[i][j] - 1
            return total

        ans = count_one_direction(grid)
        ans += count_one_direction(grid[::-1])
        return ans

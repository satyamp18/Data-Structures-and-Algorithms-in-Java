class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_normal(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            dp = [row[:] for row in mat]
            total = 0

            for r in range(m - 2, -1, -1):
                for c in range(n):
                    if dp[r][c] == 0:
                        continue
                    if c == 0 or c == n - 1:
                        continue
                    best = min(dp[r + 1][c - 1], dp[r + 1][c], dp[r + 1][c + 1])
                    dp[r][c] = best + 1
                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

            return total

        normal = count_normal(grid)
        inverse = count_normal(grid[::-1])
        return normal + inverse
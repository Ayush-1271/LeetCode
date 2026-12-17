class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        d = [0] * n                     # d[i] = nums[i] - nums[i-1]
        for i in range(1, n):
            d[i] = nums[i] - nums[i - 1]

        f = [1] * n                     # elements in arithmetic run ending at i
        g = [1] * n                     # elements in arithmetic run starting at i
        for i in range(1, n):
            f[i] = 2 if i == 1 or d[i] != d[i - 1] else f[i - 1] + 1
        for i in range(n - 2, -1, -1):
            g[i] = 2 if i == n - 2 or d[i + 1] != d[i + 2] else g[i + 1] + 1

        ans = min(n, max(f) + 1)        # change one element next to a run

        for i in range(1, n - 1):       # replace nums[i] to join both sides
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2:
                continue
            h = gap // 2
            left = f[i - 1] if i >= 2 and d[i - 1] == h else 1
            right = g[i + 1] if i + 2 < n and d[i + 2] == h else 1
            ans = max(ans, left + 1 + right)

        return ans
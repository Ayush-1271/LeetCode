class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        # left[i]: length of longest non-decreasing subarray ending at index i
        left = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1
                
        # right[i]: length of longest non-decreasing subarray starting at index i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
                
        # Base case: extend the longest existing subarray by 1 (capped at n)
        ans = min(n, max(left) + 1)
        
        # Try replacing nums[i] to bridge the left and right subarrays
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
                
        return ans

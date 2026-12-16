class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        p, s = [1]*n, [1]*n
        for i in range(1, n):
            if nums[i-1] <= nums[i]:
                p[i] = p[i-1] + 1
            
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                s[i] = s[i+1] + 1
            
        m = min(max(p)+1, n)
        for i in range(1, n-1):
            if nums[i-1] <= nums[i+1]:
                m = max(m, p[i-1]+1+s[i+1])
            
        return m

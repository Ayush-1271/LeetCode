class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        s = 0
        for i in range(n):
            mn = mx = nums[i]
            for j in range(i + 1, n):
                if nums[j] < mn:
                    mn = nums[j]
                elif nums[j] > mx:
                    mx = nums[j]
                s += mx - mn
        return s

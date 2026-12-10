class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        v = {b: a for a,b in enumerate(nums)}
        

        for i, j in operations:
            idx = v[i]
            nums[idx] = j

            v[j] = idx
            del v[i]
        
        return nums
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        arr = [abs(i) for i in nums]
        arr.sort(reverse=True)

        m1, m2 = arr[0], arr[1]
        p = True

        if m1 not in nums:
            m1 *= -1
            p = not p
        if m2 not in nums:
            m2 *= -1
            p = not p

        if p:
            return 100000*m1*m2
        else:
            return -1*100000*m1*m2
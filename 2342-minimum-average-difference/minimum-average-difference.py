class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        s = sum(nums)
        n = len(nums)
        s1 = 0
        f, b = [0]*n, [0]*n
        for i in range(n):
            s1 += nums[i]
            f[i] = s1//(i+1)
            #b[i] = s//(n-1-i) if n-1-i != 0 else 0
            s -= nums[i]
            b[i] = s//(n-1-i) if n-1-i != 0 else 0
            
        
        d = [abs(f[j] - b[j]) for j in range(n)]

        m = min(d)

        print(*f)
        print(*b)
        print(*d)

        return d.index(m)
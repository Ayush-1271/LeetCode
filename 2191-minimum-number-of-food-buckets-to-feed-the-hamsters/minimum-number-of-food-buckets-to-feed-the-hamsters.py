class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        f = False
        n = len(hamsters)
        a = list(hamsters)
        c = 0
        for i in range(n):
            if a[i] == 'H':
                if i > 0  and a[i-1] == 'b':
                    continue
                if i < n-1 and a[i+1] == '.':
                    a[i+1] = 'b'
                    c += 1
                elif i > 0 and a[i-1] == '.':
                    a[i-1] = 'b'
                    c += 1
                else:
                    return -1
        
        return c
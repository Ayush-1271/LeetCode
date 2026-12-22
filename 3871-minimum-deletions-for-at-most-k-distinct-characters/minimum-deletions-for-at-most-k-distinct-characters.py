class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        for ch in s:
            d[ch] = d.get(ch, 0) + 1
            
        counts = sorted(d.values())
        if len(counts) <= k:
            return 0
            
        return sum(counts[:len(counts) - k])
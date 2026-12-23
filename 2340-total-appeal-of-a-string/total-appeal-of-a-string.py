class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_seen = {}
        ans = 0
        
        for i, ch in enumerate(s):
            prev = last_seen.get(ch, -1)
            ans += (i - prev) * (n - i)
            last_seen[ch] = i
            
        return ans
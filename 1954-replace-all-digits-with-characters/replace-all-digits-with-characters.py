class Solution:
    def replaceDigits(self, s: str) -> str:
        m = list(s)
        for i in range(len(m)):
            if m[i].isdigit():
                m[i] = chr(ord('a') + (ord(m[i-1]) - ord('a') + int(m[i])%26))
        
        return ''.join(m)
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        m = ''
        for i in words:
            m += i

            if m == s:
                return True
            else:
                if len(m) >= len(s):
                    return False
        
        else:
            return False
class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n == 0 or n == 1:
            return n
        else:
            return floor(sqrt(n))
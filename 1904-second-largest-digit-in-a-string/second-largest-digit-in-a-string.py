class Solution:
    def secondHighest(self, s: str) -> int:
        '''
        l = set()
        for i in s:
            if i.isdigit():
                l.add(int(i))
        l = sorted(l)
        return l[-2] if len(l) > 1 else -1
        '''

        first = second = -1
        for ch in s:
            if ch.isdigit():
                num = int(ch)
                if num > first:
                    second, first = first, num
                elif second < num < first:
                    second = num
        return second
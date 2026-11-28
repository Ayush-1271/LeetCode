class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        max_f = max(f for f, _ in items)

        freq = [0] * (max_f + 1)
        for f, _ in items:
            freq[f] += 1

        mult_count = [0] * (max_f + 1)
        for f in range(1, max_f + 1):
            if freq[f] > 0:
                for multiple in range(f, max_f + 1, f):
                    mult_count[f] += freq[multiple]

        min_price = min(p for _, p in items)

        candidates = []
        for f, p in items:
            gain = mult_count[f] - 1
            if gain > 0 and p < 2 * min_price:
                candidates.append((p, gain))

        candidates.sort()

        ans = 0
        for p, gain in candidates:
            if budget < p:
                break
            take = min(gain, budget // p)
            ans += 2 * take
            budget -= take * p

        ans += budget // min_price
        return ans

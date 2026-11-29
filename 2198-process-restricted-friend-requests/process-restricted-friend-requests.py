class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
    
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                ans.append(True)
                continue

            allowed = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    allowed = False
                    break

            if allowed:
                parent[ru] = rv
            ans.append(allowed)

        return ans
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            root_x, root_y = find(x), find(y)
            if root_x != root_y:
                parent[root_x] = root_y

        # 1. Group connected indices
        for u, v in pairs:
            union(u, v)

        # 2. Collect indices and characters for each component
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)

        # 3. Sort characters within each component and rebuild the string
        res = list(s)
        for indices in components.values():
            chars = sorted(res[i] for i in indices)
            for idx, char in zip(indices, chars):
                res[idx] = char

        return "".join(res)

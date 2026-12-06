from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        v = defaultdict(list)
        diff = defaultdict(int) # out_degree - in_degree
        
        for a, b in pairs:
            v[a].append(b)
            diff[a] += 1
            diff[b] -= 1
            
        # Find start node (diff == 1), or default to pairs[0][0] for cycles
        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:
                start = node
                break
                
        ans = []
        def dfs(k):
            while v[k]:
                nxt = v[k].pop()
                dfs(nxt)
                ans.append([k, nxt])
                
        dfs(start)
        return ans[::-1]

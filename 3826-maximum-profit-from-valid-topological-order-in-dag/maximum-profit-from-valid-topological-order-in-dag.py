from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Build prerequisite bitmasks for each node
        need = [0] * n
        for u, v in edges:
            need[v] |= (1 << u)
            
        max_mask = 1 << n
        dp = [-1] * max_mask
        dp[0] = 0
        
        for mask in range(max_mask):
            curr_val = dp[mask]
            if curr_val == -1:
                continue
                
            # 1-based position of the next node to be placed
            pos = mask.bit_count() + 1
            
            # Bitmask of nodes not yet placed
            avail = (max_mask - 1) ^ mask
            
            while avail:
                # Extract the lowest set bit (next unplaced node)
                bit = avail & -avail
                node = bit.bit_length() - 1
                
                # Check if all prerequisites for 'node' are in 'mask'
                if (mask & need[node]) == need[node]:
                    next_mask = mask | bit
                    new_val = curr_val + score[node] * pos
                    if new_val > dp[next_mask]:
                        dp[next_mask] = new_val
                        
                # Clear the lowest set bit
                avail ^= bit
                
        return dp[max_mask - 1]

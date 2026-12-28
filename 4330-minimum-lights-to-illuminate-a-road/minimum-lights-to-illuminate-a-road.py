class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        # 1. Mark coverage of existing bulbs using a difference array
        for i, radius in enumerate(lights):
            if radius > 0:
                left = max(0, i - radius)
                right = min(n - 1, i + radius)
                diff[left] += 1
                diff[right + 1] -= 1
                
        added_bulbs = 0
        active_lights = 0
        
        # 2. Sweep across the road and greedily fill unlit gaps
        for i in range(n):
            active_lights += diff[i]
            
            if active_lights == 0:
                added_bulbs += 1
                # Place new bulb at i + 1 to cover [i, i + 2]
                active_lights += 1
                end_drop = min(n, i + 3)
                diff[end_drop] -= 1
                
        return added_bulbs

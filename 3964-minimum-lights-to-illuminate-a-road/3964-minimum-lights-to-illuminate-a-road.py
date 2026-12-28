class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights) 
        diff = [0] * (n + 1)
        for i , v in enumerate(lights):
            if v > 0: 
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
        lit_count = 0
        added_bulbs = 0
        i = 0
        while(i < n): 
            lit_count += diff[i]
            if lit_count > 0:
                i += 1
            else : 
                added_bulbs += 1
                for step in range(1, 3):
                    if i + step < n:
                        lit_count += diff[i + step]
                i += 3
        return added_bulbs
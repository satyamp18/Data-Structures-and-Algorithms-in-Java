class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Mark illuminated ranges using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Compute visibility for each position via prefix sum
        visible = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                visible[i] = True

        # Step 2: Greedily place additional bulbs
        added = 0
        i = 0
        while i < n:
            if not visible[i]:
                # Place a bulb at i + 1 (or n - 1 if near the end)
                # It illuminates [i, i + 1, i + 2]
                added += 1
                i += 3
            else:
                i += 1

        return added
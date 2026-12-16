from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # pref[i]: max length of non-decreasing subarray ending at i
        pref = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                pref[i] = pref[i - 1] + 1

        # suff[i]: max length of non-decreasing subarray starting at i
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        # Base case: 0 replacements
        ans = max(pref)

        # Try replacing nums[i] for each index i
        for i in range(n):
            left = pref[i - 1] if i > 0 else 0
            right = suff[i + 1] if i < n - 1 else 0

            # Extend only left or only right
            ans = max(ans, left + 1, right + 1)

            # Bridge left and right if nums[i - 1] <= nums[i + 1]
            if i > 0 and i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left + 1 + right)

        return ans
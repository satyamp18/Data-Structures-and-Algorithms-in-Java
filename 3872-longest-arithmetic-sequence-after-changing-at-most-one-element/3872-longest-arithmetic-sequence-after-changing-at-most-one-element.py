from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest unchanged arithmetic subarray ending at index i
        left = [1] * n
        # right[i]: length of longest unchanged arithmetic subarray starting at index i
        right = [1] * n

        for i in range(1, n):
            if i == 1 or nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        for i in range(n - 2, -1, -1):
            if i == n - 2 or nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2

        # Best answer without changing any element
        ans = max(left)

        for i in range(n):
            # Case 1: Replace index i to bridge left[i - 1] and right[i + 1]
            # Possible iff (nums[i + 1] - nums[i - 1]) is even so midpoint is an integer
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2

                # Check if the left run ending at i - 1 can use common difference d
                left_len = 1
                if i - 1 > 0 and nums[i - 1] - nums[i - 2] == d:
                    left_len = left[i - 1]

                # Check if the right run starting at i + 1 can use common difference d
                right_len = 1
                if i + 1 < n - 1 and nums[i + 2] - nums[i + 1] == d:
                    right_len = right[i + 1]

                # +1 accounts for the modified element at index i itself
                ans = max(ans, left_len + 1 + right_len)

            # Case 2: Extend the right arithmetic subarray by modifying nums[i]
            # (e.g., changing nums[0] = 1 to -2 in [1, 2, 6, 7] -> [-2, 2, 6, 7])
            if i + 1 < n:
                ans = max(ans, 1 + right[i + 1])

            # Case 3: Extend the left arithmetic subarray by modifying nums[i]
            if i - 1 >= 0:
                ans = max(ans, 1 + left[i - 1])

        return ans
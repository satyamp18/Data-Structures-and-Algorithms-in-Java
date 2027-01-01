class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # Track the 2 largest and 2 smallest numbers in one pass
        max1 = max2 = float('-inf')
        min1 = min2 = float('inf')

        for x in nums:
            if x >= max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x

            if x <= min1:
                min2 = min1
                min1 = x
            elif x < min2:
                min2 = x

        best_pair_abs = max(
            abs(max1 * max2),
            abs(min1 * min2),
            abs(max1 * min1),
        )
        return 10**5 * best_pair_abs
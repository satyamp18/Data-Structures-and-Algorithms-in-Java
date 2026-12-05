class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        new_min = min(nums) + k
        new_max = max(nums) - k
        return max(0, new_max - new_min)
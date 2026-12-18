from typing import List
from math import inf

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # Compute prefix sums for nums and cost
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        
        # dp[j] = minimum cost to divide the prefix nums[0..j-1]
        dp = [inf] * (n + 1)
        dp[0] = 0
        
        for j in range(1, n + 1):
            for i in range(j):
                # Last subarray is nums[i..j-1]
                subarray_cost = pref_nums[j] * (pref_cost[j] - pref_cost[i])
                # Penalty for starting a new subarray at index i
                k_penalty = k * (total_cost - pref_cost[i])
                
                dp[j] = min(dp[j], dp[i] + subarray_cost + k_penalty)
                
        return dp[n]
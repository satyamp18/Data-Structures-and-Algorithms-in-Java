from collections import Counter


class Solution:

  def minDeletion(self, s: str, k: int) -> int:
    # Step 1: Count frequency of each character
    counts = sorted(Counter(s).values())

    # Step 2: Determine how many distinct characters must be removed
    d = len(counts) - k
    if d <= 0:
      return 0

    # Step 3: Sum the d smallest frequencies
    return sum(counts[:d])
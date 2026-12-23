class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = [-1] * 26
        total_appeal = 0
        current_appeal = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            # Number of substrings ending at index i that contain ch
            # is (i + 1) minus the number of substrings ending at i that
            # start after last_seen[idx], which equals (i - last_seen[idx]).
            current_appeal += i - last_seen[idx]
            last_seen[idx] = i
            total_appeal += current_appeal

        return total_appeal
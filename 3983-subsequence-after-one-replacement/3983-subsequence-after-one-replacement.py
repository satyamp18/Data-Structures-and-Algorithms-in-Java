class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # earliest_end[i]: earliest index in t where s[:i + 1] finishes matching
        earliest_end = [m] * n
        pos = 0
        for i in range(n):
            while pos < m and t[pos] != s[i]:
                pos += 1
            if pos == m:
                break
            earliest_end[i] = pos
            pos += 1

        # s is already a subsequence of t (at most one replacement allows 0 replacements)
        if earliest_end[-1] < m:
            return True

        # latest_start[i]: latest index in t where s[i:] starts matching
        latest_start = [-1] * n
        pos = m - 1
        for i in range(n - 1, -1, -1):
            while pos >= 0 and t[pos] != s[i]:
                pos -= 1
            if pos < 0:
                break
            latest_start[i] = pos
            pos -= 1

        # Try replacing s[i] with any character
        for i in range(n):
            left_bound = -1 if i == 0 else earliest_end[i - 1]
            right_bound = m if i == n - 1 else latest_start[i + 1]

            # Need at least one character in t strictly between left_bound and right_bound
            if left_bound + 1 <= right_bound - 1:
                return True

        return False
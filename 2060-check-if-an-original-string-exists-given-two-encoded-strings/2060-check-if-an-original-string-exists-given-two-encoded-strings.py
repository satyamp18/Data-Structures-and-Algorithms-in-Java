from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def get_lengths(s: str, idx: int):
            """Yield all possible numeric lengths starting at s[idx]."""
            val = 0
            for k in range(idx, min(len(s), idx + 3)):
                if not s[k].isdigit():
                    break
                val = val * 10 + int(s[k])
                yield val, k + 1

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1 starts with digits -> consume a numeric prefix as wildcards (+val)
            if i < n1 and s1[i].isdigit():
                for val, ni in get_lengths(s1, i):
                    if dp(ni, j, diff + val):
                        return True
                return False

            # Case 2: s2 starts with digits -> consume a numeric prefix as wildcards (-val)
            if j < n2 and s2[j].isdigit():
                for val, nj in get_lengths(s2, j):
                    if dp(i, nj, diff - val):
                        return True
                return False

            # Case 3: s1 has surplus wildcards -> consume 1 literal from s2
            if diff > 0:
                return j < n2 and dp(i, j + 1, diff - 1)

            # Case 4: s2 has surplus wildcards -> consume 1 literal from s1
            if diff < 0:
                return i < n1 and dp(i + 1, j, diff + 1)

            # Case 5: diff == 0 -> both must have a matching literal character
            if i < n1 and j < n2 and s1[i] == s2[j]:
                return dp(i + 1, j + 1, 0)

            return False

        return dp(0, 0, 0)
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                # 1. Prefer placing a bucket to the right (i + 1)
                #    so it can potentially feed a hamster at i + 2 as well.
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3  # Skips i+1 (bucket) and i+2 (already fed if 'H')
                # 2. Otherwise, must place a bucket to the left (i - 1)
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # 3. Trapped on both sides -> impossible
                else:
                    return -1
            else:
                i += 1

        return buckets
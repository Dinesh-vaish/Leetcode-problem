class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        count = 0
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                # Prefer the right side: it can also feed an H at i+2
                if i + 1 < n and hamsters[i + 1] == '.':
                    count += 1
                    i += 3
                # Otherwise use the left side
                elif i > 0 and hamsters[i - 1] == '.':
                    count += 1
                    i += 1
                else:
                    return -1
            else:
                i += 1

        return count
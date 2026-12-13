class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> list[int]:
        n, m = len(nums), len(target)

        # lcp[k] = nums aur target[k..] ka common prefix (Z-function)
        s = nums + [None] + target
        L = len(s)
        z = [0] * L
        l = r = 0
        for i in range(1, L):
            if i < r:
                z[i] = min(r - i, z[i - l])
            while i + z[i] < L and s[z[i]] == s[i + z[i]]:
                z[i] += 1
            if i + z[i] > r:
                l, r = i, i + z[i]
        lcp = [min(z[n + 1 + k], n) for k in range(m - n + 1)]

        # run[j] = j tak ki non-increasing run ka start
        run = [0] * m
        for j in range(1, m):
            run[j] = run[j - 1] if target[j - 1] >= target[j] else j

        # sliding window multiset check
        diff, bad = {}, 0

        def change(x, d):
            nonlocal bad
            old = diff.get(x, 0)
            new = old + d
            if old == 0 and new != 0:
                bad += 1
            elif old != 0 and new == 0:
                bad -= 1
            diff[x] = new

        for x in nums:
            change(x, -1)
        for j in range(n):
            change(target[j], +1)

        ans = [0] * (m - n + 1)
        for k in range(m - n + 1):
            if k > 0:
                change(target[k - 1], -1)
                change(target[k + n - 1], +1)
            if bad == 0:
                lo = max(0, run[k + n - 1] - k)
                hi = min(lcp[k], n - 1)
                ans[k] = max(0, hi - lo + 1)
        return ans
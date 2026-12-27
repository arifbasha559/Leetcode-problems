from math import gcd

class Solution:
    def countSubarrays(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)

        # Range-add / range-sum Fenwick tree (1-indexed)
        B1 = [0] * (n + 2)
        B2 = [0] * (n + 2)

        def upd(B, i, v):
            while i <= n:
                B[i] += v
                i += i & -i

        def pre(B, i):
            s = 0
            while i > 0:
                s += B[i]
                i -= i & -i
            return s

        def range_add(l, r, v):  # inclusive, 1-indexed
            upd(B1, l, v)
            upd(B1, r + 1, -v)
            upd(B2, l, v * (l - 1))
            upd(B2, r + 1, -v * r)

        def prefix(i):  # sum over positions 1..i
            return pre(B1, i) * i - pre(B2, i)

        # Group queries by right endpoint
        by_r = [[] for _ in range(n)]
        for qi, (l, r) in enumerate(queries):
            by_r[r].append((qi, l))

        ans = [0] * len(queries)
        # Each group: [gcd, and, lo_start, hi_start] (1-indexed starts),
        # ordered by start position descending.
        groups = []

        for r in range(n):
            x = nums[r]
            new = [[x, x, r + 1, r + 1]]
            for g, a, lo, hi in groups:
                ng, na = gcd(g, x), a & x
                if new[-1][0] == ng and new[-1][1] == na:
                    new[-1][2] = lo  # extend run toward smaller starts
                else:
                    new.append([ng, na, lo, hi])
            groups = new

            # Subarrays [s, r] with AND == GCD: add 1 to each valid start s
            for g, a, lo, hi in groups:
                if g == a:
                    range_add(lo, hi, 1)

            # Answer queries ending at r: sum over starts in [l, r]
            for qi, l in by_r[r]:
                ans[qi] = prefix(r + 1) - prefix(l)

        return ans
from math import gcd

class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        count = 0
        prev = {}  # (gcd, and) -> number of subarrays ending at previous index with that pair
        for x in nums:
            cur = {}
            for (g, a), c in prev.items():
                key = (gcd(g, x), a & x)
                cur[key] = cur.get(key, 0) + c
            cur[(x, x)] = cur.get((x, x), 0) + 1  # subarray starting at x
            for (g, a), c in cur.items():
                if g == a:
                    count += c
            prev = cur
        return count
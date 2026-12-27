from collections import defaultdict

class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        positions_t = defaultdict(list)
        for j, ch in enumerate(t):
            positions_t[ch].append(j)

        seen = defaultdict(int)
        total = 0
        for i, ch in enumerate(s):
            j = positions_t[ch][seen[ch]]
            total += abs(i - j)
            seen[ch] += 1
        return total
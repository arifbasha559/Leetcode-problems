class Solution:
    def secondHighest(self, s: str) -> int:
        ans = set()
        for char in s:
            num = ord(char)
            if 48 <= num <= 57:
                ans.add(int(char))
        if len(ans) <= 1:
            return -1
        ans.remove(max(ans))
        return max(ans)
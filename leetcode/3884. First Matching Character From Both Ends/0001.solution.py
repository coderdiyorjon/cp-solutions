class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n: int = len(s)
        l: int = 0
        r: int = n - 1
        idx: int = -1
        while l <= r:
            if s[l] == s[n - l - 1]:
                idx = l
                r -= 1
            else:
                l += 1
        return idx

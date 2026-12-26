class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastSeen = {}
        L = 0
        best = 0

        for R, c in enumerate(s):
            if c in lastSeen:
                L = max(L, lastSeen[c] + 1)

            lastSeen[c] = R
            best = max(best, R - L + 1)

        return best
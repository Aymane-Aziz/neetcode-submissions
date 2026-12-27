class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        maxFreq = 0
        MaxL = 0

        for right in range(len(s)):
            c = s[right]

            count[c] = count.get(c, 0) + 1

            maxFreq = max(maxFreq, count[c])

            while (right - left + 1) - maxFreq > k:
                count[s[left]] -= 1
                left += 1

            MaxL = max(MaxL, right - left + 1)

        return MaxL
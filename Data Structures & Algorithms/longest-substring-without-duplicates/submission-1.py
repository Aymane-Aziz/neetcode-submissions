class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        MaxLenght = 0
        currentS = ""
        for c in s:
            if c not in currentS:
                currentS += c
            else :
                MaxLenght = max(MaxLenght , len(currentS))
                while c in currentS:
                    currentS = currentS[1:]
                currentS  +=c
        MaxLenght = max(MaxLenght , len(currentS))
        return MaxLenght


        
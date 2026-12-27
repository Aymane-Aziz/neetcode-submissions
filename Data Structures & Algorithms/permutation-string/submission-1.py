class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        i = 0
        L = len(s1)

        if L > len(s2):
            return False

        while i <= len(s2) - L:
            test = s1

            for j in range(i, i + L):
                c = s2[j]

                if c in test:
                    test = test.replace(c, "", 1)
                else:
                    break

            if not test:
                return True

            i += 1

        return False
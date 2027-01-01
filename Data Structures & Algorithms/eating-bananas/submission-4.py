class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        while right > left :
            hours = 0
            k = (right + left) // 2
            for p in piles:
                hours += (p + k - 1) // k
            if hours <= h:
                right = k
            else:
                left = k + 1

        return left
        

        
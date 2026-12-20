class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max = 0;
        n = len(heights)-1
        i = 0
        while i != n :
            if (n - i)*min(heights[n] , heights[i]) > max :
                max = (n - i)*min(heights[n] , heights[i])
            if heights[n] > heights[i] :
                i += 1
            else :
                n-= 1
        return max 
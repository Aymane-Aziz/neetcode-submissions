class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0

        left = 0
        right = len(height) - 1

        MaxBarL = height[left]
        MaxBarR = height[right]
        water = 0

        while left < right:
            if MaxBarL < MaxBarR:
                left += 1
                MaxBarL = max(MaxBarL, height[left])
                water += MaxBarL - height[left]
            else:
                right -= 1
                MaxBarR = max(MaxBarR, height[right])
                water += MaxBarR - height[right]

        return water

        
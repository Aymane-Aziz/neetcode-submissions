class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxArea = 0

        for i, h in enumerate(heights):
            start = i

            while stack and stack[-1][1] > h:
                width = i - stack[-1][0]
                height = stack[-1][1]
                maxArea = max(maxArea, width * height)

                start = stack[-1][0]
                stack.pop()

            stack.append((start, h))

        while stack:
            width = len(heights) - stack[-1][0]
            height = stack[-1][1]
            maxArea = max(maxArea, width * height)
            stack.pop()

        return maxArea
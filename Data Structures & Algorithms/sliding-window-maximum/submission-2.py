
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        dq = deque()

        for i in range(len(nums)):

            # 1. Remove indices outside the current window
            if dq and dq[0] <= i - k:
                dq.popleft()

            # 2. Remove smaller elements from the back
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop()

            # 3. Add current index
            dq.append(i)

            # 4. Record maximum once window is complete
            if i >= k - 1:
                output.append(nums[dq[0]])

        return output

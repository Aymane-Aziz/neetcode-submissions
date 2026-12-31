class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:

            n = (right + left) // 2

            if nums[n] == target:
                return n

            if target > nums[n]:
                left = n + 1
            else:
                right = n - 1

        return -1
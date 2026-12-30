class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def binary_search(nums, target, offset):
            if len(nums) == 0:
                return -1

            n = len(nums) // 2

            if target == nums[n]:
                return offset + n

            if target > nums[n]:
                return binary_search(nums[n+1:], target, offset + n + 1)

            else:
                return binary_search(nums[:n], target, offset)

        return binary_search(nums, target, 0)
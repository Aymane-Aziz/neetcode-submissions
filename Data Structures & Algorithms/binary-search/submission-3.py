class Solution:
    def search(self, nums: List[int], target: int) -> int:

        def binary(nums , target , offset):
            if not nums:
                return -1

            n = len(nums) //  2

            if nums[n] == target :
                return offset + n 

            if target > nums[n]:
                return binary(nums[n+1:] , target ,offset + n +1)

            else :
                return binary(nums[:n] , target ,offset)
        return binary(nums, target, 0)
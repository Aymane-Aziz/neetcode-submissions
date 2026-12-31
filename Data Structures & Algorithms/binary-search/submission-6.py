class Solution:
    def search(self, nums: List[int], target: int) -> int: 

        def binary(left  , right ):
            if left > right :
                return -1

            n =(right + left) //  2

            if nums[n] == target :
                return  n 

            if target > nums[n]:
                return binary(n+1 , right )

            else :
                return binary(left , n-1)

        return binary(0, len(nums) -1)
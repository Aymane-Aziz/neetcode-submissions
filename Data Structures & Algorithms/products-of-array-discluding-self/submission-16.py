class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # Get the length of the list
        n = len(nums)

        # Create two lists filled with 1
        prefix = [1] * n
        suffix = [1] * n

        # Calculate products from left to right
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]

        # Calculate products from right to left
        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i+1]

        # Multiply left and right products
        output = []
        for i in range(n):
            output.append(prefix[i] * suffix[i])

        return output      

        
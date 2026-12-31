class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binary_search(nums, target):
            left = 0
            right = len(nums) - 1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    return True
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return False
        k = len(matrix[0]) -1
        L = 0
        R = len(matrix) -1
        while L <= R :
            mid = (L + R) // 2

            if target >= matrix[mid][0]:

                if target <= matrix[mid][k]:
                    return binary_search(matrix[mid], target)

                L = mid + 1
    
            else :
                R = mid -1

        return False
            

        
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        k = len(matrix[0]) -1
        L = 0
        R = len(matrix) -1
        while L <= R :
            mid = (L + R) // 2

            if target >= matrix[mid][0]:

                if target <= matrix[mid][k]:
                    return target in matrix[mid]

                L = mid + 1
    
            else :
                R = mid -1

        return False
            

        
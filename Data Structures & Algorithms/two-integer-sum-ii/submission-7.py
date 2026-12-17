class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        output =[]
        i = 0
        n = len(numbers)
        while len(output) <=2 :
            if numbers[i] + numbers[n-1] > target:
                n -= 1
            elif  numbers[i] + numbers[n-1] == target :
                output.append(i+1)
                output.append(n)
                return output
            else :
                i += 1
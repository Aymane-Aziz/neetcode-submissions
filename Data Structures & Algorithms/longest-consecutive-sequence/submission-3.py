class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums = sorted(nums)
        best = []
        current =[]
        prev = -1
        seen = set()
        for num  in nums:
            if num not in seen :
                seen.add(num)
                if prev + 1 == num:
                    current.append(num)
                    prev += 1 
                else:
                    if len(current)>len(best):
                        best = current
                        current =[num]
                        prev = num
                    else :
                        current =[num]
                        prev = num 
        if len(current)>len(best):
            best = current 
        return len(best)

        
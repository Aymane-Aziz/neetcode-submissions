class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()
        s.update(nums)
        return len(s) != len(nums)



        
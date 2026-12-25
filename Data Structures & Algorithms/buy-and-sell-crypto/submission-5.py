class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        LowestPrice = float("inf")
        MaxProfit = 0
        i = 1
        for p in prices:
            LowestPrice = min(LowestPrice,p)
            MaxProfit = max(MaxProfit , p - LowestPrice)
        return MaxProfit

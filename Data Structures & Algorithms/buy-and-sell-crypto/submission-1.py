class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        stack = []
        MaxProfit = 0
        i = 0
        while i < len(prices):
            p = prices[i]
            if not stack or stack[-1] < p:
                stack.append(p)
            else :
                MaxProfit = max(MaxProfit , stack[-1] - stack[0] )
                while stack and stack[-1] > p:
                    stack.pop()
                stack.append(p)
            if stack and i == len(prices) -1:
                MaxProfit = max(MaxProfit , stack[-1] - stack[0])
            i+= 1
        return MaxProfit



        
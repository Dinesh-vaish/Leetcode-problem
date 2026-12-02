class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        max_profit = 0
        for i in range(n-1):
            if prices[i+1]>prices[i]:
                max_profit += prices[i+1]-prices[i]
        return max_profit
            
        
        
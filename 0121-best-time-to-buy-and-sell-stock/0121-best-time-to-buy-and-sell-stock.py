class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        max_price =-1
        n =len(prices)
        for i in range(n):
            max_price=max(max_price,prices[i]-min_price)
            min_price =min(min_price,prices[i])
        return max_price
        
        
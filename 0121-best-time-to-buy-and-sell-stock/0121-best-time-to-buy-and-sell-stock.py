class Solution(object):
    def maxProfit(self, prices):
        lowest = prices[0]
        best_profit = 0

        for price in prices:
            lowest = min(lowest,price)
            best_profit = max(best_profit,(price-lowest))
        return(best_profit)
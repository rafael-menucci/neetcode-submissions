class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i, n in enumerate(prices):
            next_day = i + 1
            while next_day < len(prices):
                delta = prices[next_day] - n
                if delta > 0:
                    profit = max(profit, delta)
                next_day += 1
        
        return profit
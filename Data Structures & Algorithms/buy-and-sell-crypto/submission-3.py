class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        if n < 2:
            return 0

        min_price = prices[0]
        max_profit = 0

        for i in range(1, n):
            if prices[i] < min_price:
                min_price = prices[i]
                continue

            profit = prices[i] - min_price

            if max_profit < profit:
                max_profit = profit

        return max_profit
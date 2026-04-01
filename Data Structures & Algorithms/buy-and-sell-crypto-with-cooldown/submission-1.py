class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        prev_sell, prev_buy, prev_prev_buy = 0, 0, 0
        for i in range(len(prices)-1, -1, -1):
            curr_buy = max(prev_sell - prices[i], prev_buy)
            curr_sell = max(prev_prev_buy + prices[i], prev_sell)
            prev_buy, prev_sell, prev_prev_buy = curr_buy, curr_sell, prev_buy
        return prev_buy
        
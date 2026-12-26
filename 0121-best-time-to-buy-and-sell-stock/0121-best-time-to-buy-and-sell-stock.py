class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        sell = buy +1
        res = 0
        curr_val = 0
        while sell< len(prices):
            if prices[sell]<prices[buy]:
                buy = sell
            else:
                curr_val = prices[sell] - prices[buy]
                res= max(res, curr_val)
            sell+=1
        return res    











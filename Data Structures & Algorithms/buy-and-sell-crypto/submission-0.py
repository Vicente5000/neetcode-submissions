class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        start = 0
        end = 1
        res = 0

        while end < len(prices):
            res = max(res, prices[end] - prices[start])
            if(prices[end] < prices[start]):
                start = end
            end += 1
        
        return res
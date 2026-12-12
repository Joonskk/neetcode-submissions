class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        l, r = 0, 0

        while l <= r and r < len(prices):
            if prices[l] > prices[r]:
                l = r
            else:
                curProfit = prices[r] - prices[l]
                maxP = max(maxP, curProfit)

            r += 1
        
        return maxP
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 1000000
        sell = -1
        profit = 0
        for i in prices:
            if buy > i:
                buy = i
                continue
            elif i - buy > profit:
                profit = i - buy
                
        return profit

        
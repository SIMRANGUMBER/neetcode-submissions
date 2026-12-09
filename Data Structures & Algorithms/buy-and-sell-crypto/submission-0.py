class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_P=0
        min_Price=prices[0]

        n=len(prices)

        for i in range(0,n):
            min_Price=min(min_Price,prices[i])
            max_P= max(max_P,prices[i]-min_Price)
        
        return max_P
        
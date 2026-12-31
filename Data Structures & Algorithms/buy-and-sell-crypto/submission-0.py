class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        least=prices[0]
        profit=float("-inf")
        for price in prices:
            if least>price:
                least=price
            profit=max(profit,price-least)
        return profit
                
            

        
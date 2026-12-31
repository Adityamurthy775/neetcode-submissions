class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        least=prices[0]
        profit=float("-inf")
        for price in prices:
            if least>price:
                least=price
            if profit <(price-least):
                profit=price-least
        return profit
                
            

        
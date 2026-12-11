class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        biggest = 0
        for i in prices :
            if i < min_price :
                min_price = i
            if (i - min_price) > biggest :
                biggest = i - min_price
        return biggest
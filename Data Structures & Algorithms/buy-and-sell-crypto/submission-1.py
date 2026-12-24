class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_prof = 0
        min_price = prices[0]

        for i in range(1, len(prices)):
            cur_prof = prices[i] - min_price

            max_prof = max(max_prof, cur_prof)
            min_price = min(min_price, prices[i])

        return max_prof
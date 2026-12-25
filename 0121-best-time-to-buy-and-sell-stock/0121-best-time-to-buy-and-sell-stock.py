class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        profit=0
        max_profit=0
        cheapest=1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
        for left in range(len(prices)):
            cheapest=min(cheapest,prices[left])
            profit=prices[left]-cheapest
            max_profit=max(max_profit,profit)
        if max_profit<0:
            return 0
        else:
            return max_profit
        
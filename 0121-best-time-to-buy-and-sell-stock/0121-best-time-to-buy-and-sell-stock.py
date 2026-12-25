class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        if len(prices) == 1:
            return 0

        best = 0
        mn = prices[0]
        mx = prices[0]

        for i in prices:
            if i < mn:
                mn = i
                mx = i
            if i > mx:
                mx = i
                best = max(best, mx - mn)

        return best
                
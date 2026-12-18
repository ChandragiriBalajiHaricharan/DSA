class Solution(object):
    def maximumWealth(self, accounts):
        big = 0
        for customer in accounts:
            total = 0
            for amount in customer:
                total += amount
            if total > big:
                big = total
        return big
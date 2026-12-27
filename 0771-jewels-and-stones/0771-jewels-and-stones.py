class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        sum1=0
        for i in range(len(jewels)): 
            sum1=sum1+stones.count(jewels[i])
        return sum1
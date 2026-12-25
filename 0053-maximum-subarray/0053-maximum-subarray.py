class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = 0
        result = nums[0]
        for num in  nums:
            if total < 0:
               total = 0
            total += num
            if result < total:
                result = total
        return result

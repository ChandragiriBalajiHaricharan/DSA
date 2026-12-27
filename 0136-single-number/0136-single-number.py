class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        sum=0
        if len(nums)==1:
            return nums[0]
        for i in range(len(nums)):
            sum=sum^nums[i]
        return sum
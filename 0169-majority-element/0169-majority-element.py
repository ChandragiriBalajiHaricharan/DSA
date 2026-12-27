class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        d={}
        for num in nums:
            d[num] = d.get(num,0)+1
            max_count=max(d.values())
        for key,count in d.items():
            if count==max_count:
                return key
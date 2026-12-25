class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        num1 = [0] * n
        for i in range(n):
            num1[(i + k) % n] = nums[i]
        nums[:] = num1
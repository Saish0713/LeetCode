class Solution(object):
    def runningSum(self, nums):
        currentsum = 0
        for i in range(len(nums)):
            currentsum += nums[i]
            nums[i] = currentsum

        return nums
    
        
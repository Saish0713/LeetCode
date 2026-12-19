class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        current = 0
        best = 0
        for i in nums:
            if (i == 1):
                current+=1
            else:
                best = max(best,current)
                current = 0
        return (max(best,current))
        
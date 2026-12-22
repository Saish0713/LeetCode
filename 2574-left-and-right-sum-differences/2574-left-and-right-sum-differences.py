class Solution(object):
    def leftRightDifference(self, nums):
        leftsum = 0
        rightsum = sum(nums)
        answer = []
        for i in nums:
            rightsum -=i
            answer.append(abs(leftsum-rightsum))
            leftsum +=i

        return answer
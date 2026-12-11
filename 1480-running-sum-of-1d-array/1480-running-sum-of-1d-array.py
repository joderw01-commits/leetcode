class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        result=[]
        for i in range (0,len(nums)):
            if i==0:
                x=nums[0]
                result.append(x)
            else:
                x=result[i-1]+nums[i]
                result.append(x)

        return result
        
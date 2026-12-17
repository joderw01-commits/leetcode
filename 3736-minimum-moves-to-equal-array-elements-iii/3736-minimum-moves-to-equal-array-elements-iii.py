class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        x=max(nums)
        res=0
        for i in range(len(nums)):
            while(nums[i]!=x):
                nums[i]=nums[i]+1
                res = res+1

        return res
        
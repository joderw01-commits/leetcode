class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        a=0
        b=1
        result=[]
        for i in range(n+2):
            result.append(a)
            c=a+b
            a=b
            b=c
        
        return result[-1]
            
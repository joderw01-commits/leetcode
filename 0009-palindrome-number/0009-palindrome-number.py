class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        ispal = str(x)
        y=""

        for i in range(len(ispal)-1,-1,-1):
            y = y+ispal[i]

        if y == ispal:
            return True 
        else: 
            return False
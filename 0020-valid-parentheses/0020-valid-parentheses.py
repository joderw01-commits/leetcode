class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack=[]
        for i in range(len(s)):
            if s[i] =='(' or s[i] =='[' or s[i] =='{':
                stack.append(s[i])
                continue
            if not stack:
                return False
            if s[i]==')'and stack[-1] =='(':
                stack.pop()
                continue
            if s[i]==']'and stack[-1] =='[':
                stack.pop()
                continue
            if s[i]=='}'and stack[-1] =='{':
                stack.pop()
                continue
            return False
        return not stack

         
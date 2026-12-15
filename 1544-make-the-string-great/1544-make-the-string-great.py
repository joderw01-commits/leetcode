class Solution(object):
    def makeGood(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        for i in range(len(s)):
            if not stack:
                stack.append(s[i])
                continue
            if stack[-1]==s[i].swapcase():
                stack.pop()
                continue
            stack.append(s[i])

        return "".join(stack)
            
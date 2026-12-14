class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        res=""
        stack=[]
        for i in range(len(s)):
            if not stack:
                stack.append(s[i])
                continue
            if stack[-1]==s[i]:
                stack.pop()
                continue
            stack.append(s[i])

        while stack:
            res += stack.pop()

        return res[::-1]
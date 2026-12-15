class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n=len(s)
        m=len(t)
        stack1=[]
        stack2=[]
        for i in range(n):
            if s[i] != '#':
                stack1.append(s[i])
                continue
            if s[i] == '#' and stack1:
                stack1.pop()
                continue
                
        for i in range(m):
            if t[i] != '#':
                stack2.append(t[i])
                continue
            if t[i] == '#' and stack2:
                stack2.pop()
                continue

        if stack1==stack2:
            return True
        else:
            return False        
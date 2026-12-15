class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        stack=[]
        for i in range(len(operations)):
            if operations[i] != 'C' and operations[i] != 'D' and operations[i] != '+':
                stack.append(int(operations[i]))
                continue
            if operations[i] == 'C':
                stack.pop()
                continue
            if operations[i] == 'D':
                x=stack[-1]
                stack.append(x*2)
                continue
            if operations[i] == '+':
                a=stack[-1]
                b=stack[-2]
                stack.append(a+b)
                continue 
        result=sum(stack)
        return result

        
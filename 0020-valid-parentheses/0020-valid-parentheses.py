class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for ch in s:
            if(ch=='('):
                stack.append(')')
            elif(ch=='['):
                stack.append(']')
            elif(ch=='{'):
                stack.append('}')
            else:
                if(len(stack)>0 and ch==stack[-1]):
                    stack.pop()
                else:
                    return False
        if(len(stack)==0):
            return True
        else:
            return False
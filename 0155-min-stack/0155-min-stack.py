class MinStack:

    def __init__(self):
        self.mainstack=[]
        self.minstack=[]

    def push(self, value: int) -> None:
        self.mainstack.append(value)
        if(len(self.minstack)==0 or value <= self.minstack[-1]):
            self.minstack.append(value)
        
    def pop(self) -> None:
        if(len(self.mainstack)!=0 and len(self.minstack)!=0):
            if(self.mainstack[-1]==self.minstack[-1]):
                self.minstack.pop()
            self.mainstack.pop()     

    def top(self) -> int:
        return self.mainstack[-1]        

    def getMin(self) -> int:
        return self.minstack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
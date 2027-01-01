class MinStack:

    def __init__(self):
        # list
        self.stack = []
        self.minstack = []
        self.current_min = float("inf")
        
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        oldMin = self.current_min
        self.current_min = min(val, self.current_min)
        if val <= oldMin:
            self.minstack.append(oldMin)

    def pop(self) -> None:
       popped = self.stack.pop()
       if popped == self.current_min:
            self.current_min = self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.current_min
        

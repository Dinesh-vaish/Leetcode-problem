class MyQueue:
    def __init__(self):
        self.InStack =[]
        self.outStack =[]
    def push(self, x: int) -> None:
        self.InStack.append(x)
    def pop(self) -> int:
        if not self.outStack:
            while self.InStack:
                self.outStack.append(self.InStack.pop())
        return self.outStack.pop()
    def peek(self) -> int:
        if not self.outStack:
            while self.InStack:
                self.outStack.append(self.InStack.pop())
        return self.outStack[-1]
    def empty(self) -> bool:
        return not self.InStack and  not self.outStack
# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
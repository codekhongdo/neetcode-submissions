class MyQueue:

    def __init__(self):
        self.quene=[]

    def push(self, x: int) -> None:
        self.quene.append(x)

    def pop(self) -> int:
       return self.quene.pop(0) 
        

    def peek(self) -> int:
        return self.quene[0]

    def empty(self) -> bool:
        return len(self.quene)==0


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
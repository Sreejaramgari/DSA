# by using class and creating object
class Stack:
    def __init__(self):
        self.stack = []
        #push
    def push(self,data):
        self.stack.append(data)

        #pop
    def pop(self):
        if self.is_empty():
            return "Stack is Empty"
        return self.stack.pop()
    
        #peek
    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.stack[-1]
        
        #isEmpty
    def is_empty(self):
        return len(self.stack) == 0
    
        #size
    def size(self):
        return len(self.stack)
s = Stack()
s.push(10)
s.push(20)
s.push(30)
print("Top:", s.peek())
print("Popped:", s.pop())
print("Size:", s.size())
print("Is Empty:", s.is_empty())
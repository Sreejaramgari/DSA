class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, data):
        self.queue.append(data)

    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"
        return self.queue.pop(0)
    def peek(self):
        if self.is_empty():
            return "Queue is empty"
        return self.queue[0]
    
    def is_empty(self):
        return len(self.queue) == 0
    
    def size(self):
        return len(self.queue)
q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Queue:", q.queue)
print("Dequeue:", q.dequeue())
print("Peek:", q.peek())
print("Size:", q.size())
print("Is Empty:", q.is_empty())

#Better implementation(using deque- Efficient)
from collections import deque

q = deque()

q.append(10)
q.append(20)
q.append(30)

print("Queue:", q)

print("Dequeue:", q.popleft()) #removes from element
print("Peek:", q[0])


#reversing a queue(by using stack(list))
from collections import deque

q = deque([1, 2, 3, 4, 5])
stack = []

#step 1:push into stack
while q:
    stack.append(q.popleft())
#step 2 : push back to queue
while stack:
    q.append(stack.pop())

print("Reversed Queue:", q)


#checking if queue is empty or not

from collections import deque

q = deque([1, 2, 3, 4, 5])

if not q:#check queue is empty
    print("Queue is empty")
else:
    print("Queue:", q)

#checking if queue is empty or not

from collections import deque

q = deque()

if not q:#check queue is empty
    print("Queue is empty")
else:
    print("Queue:", q)

#implement queue using two stacks
class QueueUsingStacks:
    def __init__(self):
        self.s1 = [] #enqueue
        self.s2 = [] #dequeue
    def enqueue(self, x):
        self.s1.append(x)
    def dequeue(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        if not self.s2:
            return "Empty"
        
        return self.s2.pop()
    
q = QueueUsingStacks()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
print(q.dequeue()) #10
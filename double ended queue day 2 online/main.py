#Insertion and deletion in deque
from collections import deque
dq=deque()
n=int(input("Enter queue size:"))
for i in range(n):
    value=int(input("Enter value:"))
    dq.append(value)
print("Deque", dq)
dq.appendleft(5)
print("After Append_left",dq)
dq.pop()
print("After pop right side:",dq)
dq.popleft()
print("After pop left side:",dq)

#
from collections import deque
dq = deque([10, 20, 30])
print(dq.index(20))
dq.insert(1, 40)
print(dq)
dq.remove(20)
print(dq)
x = deque(maxlen=3)
x.append(10)
x.append(20)
x.append(30)
x.append(40)
print(x)
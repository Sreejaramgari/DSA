#monotonic stack --->it maintains a stack in increasing or decreasing
#n=5
#2 3 5 2 4 1 7 9
#[3]
#[3 5 2]
#2<3<5
#3 popped 5 popped
#[2]
#[2 4]
# 2 popped 4 popped
#[1]
#[1, 7]
#[1 7 9]
#increasing
stack=[]
n = int(input("Enter the stack size: "))
for i in range(n):
    num = int(input("Enter value: "))
    while stack and stack[-1] > num:
        stack.pop()
    stack.append(num)
    print("Current stack", stack)
print("\n Monotonic increasing stack: ",stack)

#decreasing
stack=[]
n = int(input("Enter the stack size: "))
for i in range(n):
    num = int(input("Enter value: "))
    while stack and stack[-1] < num:
        stack.pop()
    stack.append(num)
    print("Current stack", stack)
print("\n Monotonic increasing stack: ",stack)

#bitonic stack--->half of stack is increasing and the remaining stack will be decreasing from a peak value
#1 3 5 7 9 8 6 4 2
#9 7 5 3 1 2 4 6 8
stack=[]
n = int(input("Enter the stack size: "))
arr = list(map(int, input("Enetr values: ").split()))
for i in range(0, len(arr), 2):
    print(arr[i], end=' ')
for i in range(1, len(arr), 2):
    stack.append(arr[i])
while stack:
    print(stack.pop(), end=' ')




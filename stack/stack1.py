#By using BUilt in functions
stack = []
#push
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack after push:", stack)
#pop
removed = stack.pop()
print("Popped Element:", removed)
print("Stack after pop:", stack)
#peek
top = stack[-1]
print("Top element:", top)
#Is Empty
print("IS stack empty ?", len(stack) == 0)
#size
print("Stack size:", len(stack))
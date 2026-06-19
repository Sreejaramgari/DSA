#by using Deque
from collections import deque
stack = deque()

#push
stack.append(10)
stack.append(20)
print(stack)

#pop
stack.pop()
print(stack)

#peek 
print(stack[-1])

#applications
#checking valid parenthesis
# check if string is going to have valid parenthesis
#valid "()","()[]{}","({[]})" 
#invalid "(]"
def isValid(s):
    stack = []
    mapping = {')': '(', '}':'{', ']':'['}

    for ch in s:
        if ch in mapping:
            if not stack or stack[-1] != mapping[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return len(stack) == 0
s = input("Enter a string of brackets: ")

if isValid(s):
    print("Valid Parentheses")
else:
    print("Invalid Parentheses")

#CHECKING BALANCING PARENTHESES
def isBalanced(s):
    stack = []

    for ch in s:
        if ch == '(':
            stack.append(ch)                                    
        else:
            if not stack:
                return False
            stack.pop()
    return len(stack) == 0
s = input("Enter a string of brackets:")
if isBalanced(s):
    print("Valid parentheses")
else:
    print("Invalid Parentheses") 

#REMOVING OUTER PARENTHESES
def removeOuterParentheses(s):
    result = ""
    count = 0

    for ch in s:
        if ch == '(':
            if count > 0:
                result += ch
            count += 1
        else:
            count -= 1
            if count > 0:
                result += ch
    return result
s = '(()())'
print(removeOuterParentheses(s))
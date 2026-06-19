#printing the numbers from 1 to N
#for loop
for i in range(1, 6):
    print(i)
#while loop
i = 1
while i <= 5: #1<5#2<5#3<5#4<5
    print(i)
    i += 1

#for loop where input from user
n = int(input("Enter no: "))
for i in range(1, n + 1):
        print(i)
#while loop
n = int(input("Enter no: "))
i = 1
while i <= n:
    print(i)
    i += 1
#printing sum of numbers
def sum(n):
    total = 0
    for i in range(1, n+1):
        total += i  #total = total + i
    return(total)
def main():
    n = int(input("Enter a number: "))
    print("sum: ", sum(n))
main()
#finding even nos from 1 to n
def even_nos(n):
    count = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i)
            count += 1
    return count
def main():
    n = int(input("Enter no: "))
    print("Even numbers: ", even_nos(n))
main()

#taking input from student and displaying it
name = input("Enter name: ")
course = input("Enter Course: ")
print("Your name is : ", name)
print("Your Course is: ", course)

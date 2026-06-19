#Print numbers fron 1 to N

def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

def main():
    n = int(input("Enter number: "))
    print_numbers(n)

if __name__ == "__main__ ":
    main()


#Sum of first N numbers
def calculate_sum(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

def main():
    n = int(input("Enter number: ")
    print("Sum: ", calculate_sum(n))
            
if __name__ == "__main__ ":
    main()

#or
def calculate_sum(n):
    total = 0
    for i in range(1, n+1):
        total += i
    return total
def main():
    n = int(input("Enter number: "))
    print("Sum: ", calculate_sum(n))

main()

#check weather the number is even or odd
def print_even(n):
    for i in range(1, n+1):
        if i % 2 == 0:
            print(i)
def main():
    n = int(input("Enter number: "))
    print_even(n)

main()
# printing the numbers from 1 to N
#for loop
for i in range(1, 6):
    print(i)
#while loop
i = 1
while i <= 5:
    print(i)
    i += 1
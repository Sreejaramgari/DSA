''''reverse a string/array'''''

def reverse_arr(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr


arr = list(map(int, input("Enter values: ").split()))

print("Original array:", arr)

reversed_arr = reverse_arr(arr)

print("Reversed array:", reversed_arr)

#palindrome
def palindrome(str):
    left = 0
    right = len(arr)-1
    while left<right:
        if str[left] != str[right]:
            return False
        left += 1
        right -= 1
    return True
str = input("Enter a string: ")
if palindrome(str):
    print(f'{str} is a palindrome')
else:
    print(f'{str} is not palindrome')

#-pointer from one side
#remove duplicate values from array
def remove_dup(nums):
   if len(nums)==0:
      return e
   slow = 0
   fast = 1
   while fast < len(nums):
      if nums [fast] != nums [slow]:
         slow+=1
         nums [slow]= nums [fast]
         fast+=1
         return slow+1
nums = list(map(int, input("Enter values with some duplicates:").split()))
print("Original array:", nums)
length=remove_dup(nums)
print("Array after deleting duplicates:", nums[:length])
print("number of unique elements", length)


##move all zeroes to the right of array
def move_zeros(arr):
    slow = 0   
    for fast in range(len(arr)):
        if arr[fast] !=0:
            arr[slow],arr[fast]=arr[fast], arr[slow]
            slow += 1
    return arr
arr=list(map(int, input("Enter values: ").split()))
print("original Array:", arr)
result=move_zeros(arr)
print("After Moving Zeros:", result)


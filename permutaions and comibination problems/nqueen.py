#permutations and combinations with backtracking

def permutations(arr, path, used):
    if len(path)==len(arr):
        print(path)
        return
    for i in range(len(arr)):
        if not used[i]:
            used[i] = True
            path.append(arr[i])
            permutations(arr, path, used)
            path.pop() #backtracking point
            used[i]=False
nums=list(map(int, input("Enter values: ").split()))
used = [False] *  len(nums)
print("permutations: ")
permutations(nums, [], used)

#Maze possible paths
def solve(maze,row,col,path):
    n=len(maze)
    if row==n-1 and col==n-1:
        print(path)
        return
    if row+1<n and maze[row+1][col]==1:
        solve(maze, row+1, path+'D')
    if col+1<n and maze[row][col+1]==1:
        solve(maze, col+1, path+"R")
n=int(input("Enter the maize size: "))
maze=[]
print("Enter maze (1=open, 0=blocked):")
for i in range(n):
    row=list(map(int, input().split()))
    maze.append(row)
print("Paths:")
solve(maze, 0, 0, '')

#
'''4X4
. Q . .
. . . Q
Q . . .
. . Q .'''
def is_safe(board, row, col, n):
    for i in range(row):#upper column check
        if board[i][col]=='Q':
            return False
    i, j= row-1, col-1 # upper left diagnol
    while i>=0 and j>=0:
        if board[i][j]=='Q':
            return False
        i-=1
        j-=1
    i, j= row-1, col+1
    while i>=0 and j<n:
        if board[i][j]=='Q':
            return False
        i-=1
        j-=1
    return True 
def solve(board, row, n):
    if row==n:
        for r in board:
            print(" ".join(r))
        print()
        return
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col]= 'Q'
            solve(board, row+1, n)
            board[row][col]= '.' #backtrack
n= int(input("Enter board size:"))
board= [['.' for _ in range(n)] for _ in range(n)]
print(board)
print("solution:")
solve(board, 0, n)
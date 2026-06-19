#conversion of BST to min heap
class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
#insert bst
def insert(root, value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root
def inorder(root, arr):
    if root:
        inorder(root.left, arr)
        arr.append(root.data)
        inorder(root.right)
def bstminheap(root, arr):
    if root is None:
        return
    root.data = arr.pop()
    bstminheap(root.left, arr)
    bstminheap(root.right, arr)
def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)
values = list(map(int, input().split()))
root = None
for v in values:
    root= insert(root,v)
arr= []
inorder(root, arr)
bstminheap(root, arr)
preorder(root)
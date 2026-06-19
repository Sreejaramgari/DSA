class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class bst:
    def insert(self,root,value):
        if root is None:#tree empty
            return node(value)
        if value<root.data:
            root.left = self.insert(root.left, value)
        else:
            root.right = self.insert(root.right, value)
        return root

#deletion
def minValue(self, node):
    curr = node
    while curr.left is not None:
        curr = curr.left
    return curr
def delete(self, root, value):
    if root is None:#tree empty
        return root(value)
    if value<root.data:
        root.left = self.delete(root.left, value)
    elif value>root.data:
        root.right = self.delete(root.right, value)
    else:
        if root.left is None and root.right is None:
            return None
        elif root.left is None:
            return root.right 
        elif root.right is None:
            return root.left
        temp = self.minValue(root.right)
        root.data = temp.data
        root.right = self.delete(root.right,temp.data)
    return root
def inorder(self,root):
        if root:
            self.inorder(root.left)
            print(root.data, end = " ")
            self.inorder(root.right)
tree = bst()
root = None
n = int(input("Enter how many nodes you want to enter:"))
for i in range(n):
    value = int(input("Enter value:"))
    root = tree.insert(root, value)
print("\n BST before deletion:")
tree.inorder(root)
delete_value = int(input("\n\n Enter the value to be deleted:"))
root = tree.delete(root,delete_value)
print("\n BST after deletion:")
tree.inorder(root)

##searching
class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class bst:
    def insert(self,root,value):
        if root is None:#tree empty
            return node(value)
        if value<root.data:
            root.left = self.insert(root.left, value)
        else:
            root.right = self.insert(root.right, value)
        return root
    def serach(self, root, key):
        if root is None:
            return False
        if root.data==key:
            return True
        #left sub tree search
        if key<root.data:
            return self.search(root.right,key)
tree = bst()
root = None
n = int(input("Enter how many nodes you want to enter:"))
for i in range(n):
    value = int(input("Enter value:"))
    root = tree.insert(root, value)
key = int(input("\n\n Enter value to search"))
if tree.search(root, key):
    print(key, "found bst")
else:
    print(key, "not found bst")
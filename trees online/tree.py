''' creating a node and creating a tree with nodes and connecting the tree with edges'''

class node:
    def __init__(self, data):
        self.data = data#root
        self.left = None#left child
        self.right = None #right chile
root = node(10)
root.left = node(5)
root.right = node(20)
root.left.left = node(3)
root.left.right = node(7)
print(root.data)


#tree traversals
#inorder
#preorder
#postorder
#preorder
class node:
    def __init__(self, data):
        self.data = data#root
        self.left = None#left child
        self.right = None #right child
def preorder(node):
    if node:
        print(node.data, end= "")
        preorder(node.left)
        preorder(node.right)
root = node(10)
root.left = node(5)
root.right = node(20)
root.left.left = node(3)
root.left.right = node(7)
print("preorder", preorder(root))


#postorder
class node:
    def __init__(self, data):
        self.data = data#root
        self.left = None#left child
        self.right = None #right child
def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.data, end= "")
root = node(10)
root.left = node(5)
root.right = node(20)
root.left.left = node(3)
root.left.right = node(7)
print("postorder:", postorder(root))

#inorder
class node:
    def __init__(self, data):
        self.data = data#root
        self.left = None#left child
        self.right = None #right child
def inorder(node):
    if node:
        inorder(node.left)
        print(node.data, end= "")
        inorder(node.right)
root = node(10)
root.left = node(5)
root.right = node(20)
root.left.left = node(3)
root.left.right = node(7)
print("inorder:", inorder(root))


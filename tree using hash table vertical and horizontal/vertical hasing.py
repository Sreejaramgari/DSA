#for networking we use vertical order tree traversal

from collections import defaultdict, deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def buildtree(values):
    if not values or values[0] == -1:
        return None

    root = Node(values[0])
    q = deque([root])
    i = 1

    while q and i < len(values):
        nn = q.popleft()

        if i < len(values) and values[i] != -1:
            nn.left = Node(values[i])
            q.append(nn.left)
        i += 1

        if i < len(values) and values[i] != -1:
            nn.right = Node(values[i])
            q.append(nn.right)
        i += 1

    return root


def verticalorder(root):
    if not root:
        return

    p = defaultdict(list)
    q = deque([(root, 0)])

    while q:
        nn, hd = q.popleft()

        p[hd].append(nn.data)

        if nn.left:
            q.append((nn.left, hd - 1))

        if nn.right:
            q.append((nn.right, hd + 1))

    for hd in sorted(p):
        print(*p[hd])


n = int(input("Enter number of nodes: "))
values = list(map(int, input("Enter node values: ").split()))

root = buildtree(values)
verticalorder(root)

#boundaries
class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def boundary(root):
    if not root:
        
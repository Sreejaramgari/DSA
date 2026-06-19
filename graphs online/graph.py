#operation-1:add a vertex in the graph
graph={}
vertex = input("Enter vertex to add:")
if vertex not in graph:
    graph[vertex] = []
    print("Vertex added succesfully")
else:
    print("Vertex already exists")
print("Graph:", graph)


#operation 2: add two vertices with an edge in graph
graph={}
n = int(input("Enter no of vertices:"))
for i in range(n):
    vertex=input("Enter vertex: ")
    graph[vertex] = []
v1=input("Enter vertex-1: ")
v2=input("Enter vertex-2: ")

if v1 in graph and v2 in graph:
    graph[v1].append(v2)
    graph[v2].append(v1)
    print("Edge added successfully")
else:
    print("Vertex not found")
print("Graph: ")
print(graph)

#operation 3: delete a vertex in graph
graph={
    'A':['B'],
    'B':['A','C'],
    'C':['B']
}
vertex=input("Enter vertex u want to delete:")
if vertex in graph:
    graph.pop(vertex)
    for i in graph:
        if vertex in graph[i]:
            graph[i].remove(vertex)
    print("Vertex removed")
else:
    print("Vertex not found")
print("Graph:")
print(graph)

#operation 4:delete a edge in the graph
graph={
    'A':['B'],
    'B':['A','C'],
    'C':['B']
}
v1 = input("Enter vertex-1:")
v2 = input("Enter vertex-2:")
if v1 in graph and v2 in graph:
    if v2 in graph[v1]:
        graph[v1].remove(v2)
    if v1 in graph[v2]:
        graph[v2].remove(v1)
    print("Edge removed..")
else:
    print("Vertex not found")
print("Graph:")
print(graph)

#BFS-->Breadth first search(uses queue)
from collections import deque
graph={
    'A':['B','C'],
    'B':['D','E'],
    'C':[],
    'D':[],
    'E':[]
}
visited=set()
queue=deque(['A'])
while queue:
    node = queue.popleft()
    if node not in visited:
        print(node, end = " ")
        visited.add(node)
        for adj in graph[node]:
            queue.append(adj)

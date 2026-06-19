import heapq

def dijkstra(graph, start):
    distance={}
    for node in graph:
        distance[node]= 9999
    distance[start]=0
    x = [(0, start)]
    while x:
        cd, cn = heapq.heappop(x)
        for adj, cost in graph[cn]:
            nd = cd + cost
            if nd<distance[adj]:
                distance[adj]=nd
                heapq.heappush(x, (nd, adj))
    return distance
graph = {'A':[('B', 1), ('C', 4)],
         'B':[('C', 2), ('D', 5)],
         'C':[('D', 1)],
         'D':[]
}
start = input("Enter starting node: ")
result=dijkstra(graph, start)
print("Shortest distance")
for node in result:
    print(start, 'to', node,"=", result[node])


import heapq

def dijkstra(graph, source):
    #Initialize distances
    dist = {node: float('inf') for node in graph}
    dist[source] = 0

    #MIn Heap(distance, node)
    pq = [(0, source)]

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        #Skip if already found better path
        if current_dist > dist[current_node]:
            continue

        #Explore Neighbors
        for neighbor, weight in graph[current_node]:
            distance = current_dist + weight

            #Relaxation
            if distance < dist[neighbor]:
                dist[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return dist
    
#Example Graph(Adjacency List)
graph = {
    'A':[('B',1),('C',4)],
    'B':[('C',2),('D',5)],
    'C':[('D',1)],
    'D':[]
}

result = dijkstra(graph, 'A')
print(result)


#example 2
import heapq
def dijkstra(graph, source):
    # initilize distances
    dist = { node: float('inf') for node in graph}
    dist[source] = 0
    # min Heap(distance, node)
    pq = [(0,source)]
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        # Skip if alredy found better path
        if current_dist > dist[current_node]:
            continue
        # Exploring neighbor
        for neighbor, weight in graph[current_node]:
            distance = current_dist + weight
            # relaxation
            if distance < dist[neighbor]:
                dist[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    return dist
# Example
graph = {
    'A':[('B',1),('C',4)],
    'B':[('C',2),('D',5)],
    'C':[('D',1)],
    'D':[]
}
result = dijkstra(graph,'A')
print(result)

# real world example of dijkstras algorithm

import heapq
def gps(graph, start, end):
    distance = {}
    for city in graph:
        distance[city]=99999
    distance[start]=0
    route={}
    x = [(0, start)]
    while x:
        cd, cc=heapq.heappop(x)
        for next, weight in graph[cc]:
            nd= cd+weight
            if nd<distance[next]:
                distance[next]=nd
                route[next]=cc
                heapq.heappush(x, (nd, next))
    path=[]
    city=end
    while city != start:
        path.append(city)
        city=route[city]
    path.append(start)
    path.reverse()
    print("\n Shortest path: ")
    print("->".join(path))
    print("\n Total Distance:", distance[end], "KM")
graph = {'Hyderabad':[('Vijaywada', 275), ('Warangal', 150)],
         'Warangal':[('Hyderabad', 150), ('Vijaywada', 200)],
         'Vijaywada': [('Hyderabad', 275), ('Warangal', 200), ('Chennai', 450)],
         'Chennai':[('Vijaywada', 450)]
         }
'''H+W+V+C = 150+200+450=800
H+V+C= 725'''

start=input("Enter starting city: ")
end = input("Enter Destination: ")
gps(graph, start, end)


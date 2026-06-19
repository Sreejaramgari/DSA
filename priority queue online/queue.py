#priority Queue of priority
#Hospital Management using priority
#Emergency follow up consultation

import heapq
pq=[]
heapq.heappush(pq,(2, "Consultation"))
heapq.heappush(pq,(1, "Emergency"))
heapq.heappush(pq,(3, "Followup"))
while pq:
    priority, task=heapq.heappop(pq)
    print(priority, task)

#types of priority queue
#1)Min priority queue
#2)Max priority queue

#min priority queue
import heapq
pq=[]
n = int(input("Enter size of queue: "))
for _ in range(n):
    x = int(input("Enter elements: "))
    heapq.heappush(pq, x)
print("Prioroty Queue ", pq)
while pq:
    print("removed ", heapq.heappop(pq))

#max priority queue
#min priority queue
import heapq
pq=[]
n = int(input("Enter size of queue: "))
for _ in range(n):
    x = int(input("Enter elements: "))
    heapq.heappush(pq, -x) #-x for max
print("Prioroty Queue ", pq)
while pq:
    print("removed ", -heapq.heappop(pq)) #-heapq.heappop(pq) for max

#Kth largest element
#11-6
#33-4
#22-5
#66-1


#kth largest element using heapq(max)
import heapq
arr=list(map(int, input("Enter elements: ").split()))
k = int(input("Enter k: "))
result = heapq.nlargest(k, arr)
print(f"{k}th largest element :", result[-1])

#kth largest element using min heap
import heapq
arr=list(map(int, input("Enter elements: ").split()))
k = int(input("Enter k: "))
heap=arr[:k]
heapq.heapify(heap)
for num in arr[k:]:
    if num > heap[0]:
        heapq.heappop(heap)
        heapq.heappush(heap, num)
print(f"{k}th largest element: ", heap[0])



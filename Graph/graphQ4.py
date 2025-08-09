from collections import defaultdict
import heapq as hp

def dij(src,arr):
    min_arr=[(0,src)]
    dist=[float('inf')]*(len(arr)+1)
    dist[src]=0
    seen=set()
    while min_arr:
        d,u=hp.heappop(min_arr)
        if u in seen:
            continue
        seen.add(u)
        for v,w in arr[u]:
            if v not in seen and d+w<dist[v]:
                dist[v]=d+w
                hp.heappush(min_arr,(dist[v],v))
    print("Shortest delivery times from warehouse ",src)
    for i in range(len(dist)):
        print("Location",i,"->",dist[i],"minutes")

roads = [
    (0, 1, 7),
    (0, 2, 9),
    (0, 5, 14),
    (1, 2, 10),
    (1, 3, 15),
    (2, 3, 11),
    (2, 5, 2),
    (3, 4, 6),
    (4, 5, 9)
]

q=defaultdict(list)
for u,v,w in roads:
    q[u].append((v,w))
dij(0,q)
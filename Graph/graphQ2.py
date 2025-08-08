from collections import defaultdict,deque

def add(u,v,q):
    q[u].append(v)
    q[v].append(u)

def bfs(q,src):
    q1=deque([src])
    seen=set()
    while q1:
        node=q1.popleft()
        seen.add(node)
        print(node,end=" ")
        for i in q[node]:
            if i not in seen:
                q1.append(i)


q=defaultdict(list)
add("P","Q",q)
add("P","R",q)
add("Q","S",q)
add("R","T",q)
add("T","U",q)
bfs(q,"P")
from collections import defaultdict
import heapq as hp


def prims(q):
    min_arr=[(0,"A","A")]
    seen=set()
    tot=0
    bool1=False
    print("Selected Edges in MST")
    while min_arr:
        w,u,p= hp.heappop(min_arr)
        if u in seen:
            continue
        seen.add(u)
        if bool1:
            print(p, "->", u, "weight", w)
        bool1=True
        tot+=w
        for v,w in q[u]:
            if v not in seen:
                hp.heappush(min_arr,(w,v,u))
    print("The total cost",tot)


def dij(q,src):
    l1=[float('inf')]*len(q)
    l1[0]=0
    v1={"A":0,"B":1,"C":2,"D":3,"E":4}
    min_arr=[(0,src)]
    seen=set()
    while min_arr:
        d,u=hp.heappop(min_arr)
        if u in seen:
            continue
        seen.add(u)
        for v , w in q[u]:
            val1=v1[v]
            if v not in seen and d+w<l1[val1]:
                l1[val1]=d+w
                hp.heappush(min_arr,(w,v))
    print(l1)


q=defaultdict(list)

q["A"].append(("B",2))
q["A"].append(("C",3))
q["B"].append(("C",1))
q["B"].append(("D",4))
q["C"].append(("D",5))
q["C"].append(("E",6))
q["D"].append(("E",7))
prims(q)
print("The output of the dijiksra ")
dij(q,"A")
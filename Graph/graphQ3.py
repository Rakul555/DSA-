from collections import defaultdict
import heapq as hp

class graph:
    def add(self,u,v,w,q):
        q[u].append((v,w))

    def prims1(self,arr, q):
        seen = set()
        self.ind=1
        self.tot = 0
        def f(self, a):
            min_arr = [(0, a,0)]
            if a in seen:
                return
            print("Component",self.ind)
            self.ind+=1
            bool1=False
            while min_arr:
                w, u , p = hp.heappop(min_arr)
                if u in seen:
                    continue
                if bool1:
                    print(p,"-",u,"=",w)
                bool1=True
                seen.add(u)
                self.tot += w
                for v, w in q[u]:
                    if v not in seen:
                        hp.heappush(min_arr, (w, v ,u))
        for i in arr:
            f(self,i)
        print("Total minimum cost of the n/w",self.tot)


arr=["P", "Q", "R", "S", "T", "U"]
q=defaultdict(list)
arr1=[["P", "Q",4],["Q","R",1],["S","T",3],["T",'U',2]]
gra=graph()
for i in arr1:
    gra.add(i[0],i[1],i[2],q)
gra.prims1(arr,q)
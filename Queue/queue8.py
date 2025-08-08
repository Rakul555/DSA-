from collections import deque
arr=[12, -1, -7, 8, 15, 30, 16, 28]
k=int(input())
q=deque()
for i in range(len(arr)):
    while q and q[0]<=i-k:
        q.popleft()
    if arr[i]<0:
        q.append(i)
    if i>=k-1:
        if q:
            print(arr[q[0]],end=" ")
        else:
            print(0,end=" ")
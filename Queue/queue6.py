from collections import deque
arr=[12, -1, -7, 8, 15, 30, 16, 28]
k=3
q=deque()
ans=[]
for i in range(k):
    if arr[i]<0:
        q.append(i)
print(q)
for i in range(k,len(arr)):
    if q:
        ans.append(arr[q[0]])
    else:
        ans.append(0)
    while q and q[0]<=i-k:
        q.popleft()
    if arr[i]<0:
        q.append(arr[i])
    print(q)
if q:
    ans.append(arr[q[0]])
else:
    ans.append(0)
# print(ans)
from collections import deque
arr=list(map(int,input().split()))
k=int(input())
q=deque(arr)
ans=deque()
for i in range(k):
    ans.appendleft(q.popleft())
while q:
    ans.append(q.popleft())
print(ans)
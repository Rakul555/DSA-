from collections import deque
arr=[1,2,3,4,5,6]
n=(len(arr)//2)
q=deque(arr)
temp=deque()
for i in range(n):
    temp.append(q.popleft())
ans=deque()
for i in range(n):
    ans.append(temp.popleft())
    ans.append(q.popleft())
print(ans)
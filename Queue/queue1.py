from collections import deque
arr=[1,2,3,4,5]
q=deque(arr)
stack=[]
while q:
    stack.append(q.popleft())
while stack:
    q.append(stack.pop())
print(q)
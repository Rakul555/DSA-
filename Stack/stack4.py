arr=[73, 74, 75, 71, 69, 72, 76, 73]
stack=[]
res=[0]*len(arr)
for i in range(len(arr)-1,-1,-1):
    while stack and arr[stack[-1]]<=arr[i]:
        stack.pop()
    if stack:
        res[i]=stack[-1]-i
    stack.append(i)
print(res)

arr=[100, 80, 60, 70, 60, 75, 85]
stack=[]
stack1=[]
span=[0]*len(arr)
for i in range(len(arr)):
    while stack and arr[stack[-1]]<arr[i]:
        stack.pop()
    if not stack:
        span[i]=i+1
    else:
        span[i]=i-stack[-1]
    stack.append(i)
print(span)

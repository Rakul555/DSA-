str1="2[3[b]1[ab]]"
stack=[]
ans=""
for i in str1:
    if i=="]":
        while stack and stack[-1]!="[":
            if stack[-1].isalpha():
                ans=stack.pop()+ans
            elif stack[-1].isnumeric():
                ans=int(stack.pop())*ans
        stack.pop()
    else:
        stack.append(i)
while stack:
    if stack[-1].isalpha():
        ans = stack.pop() + ans
    elif stack[-1].isnumeric():
        ans = int(stack.pop()) * ans
print(ans)
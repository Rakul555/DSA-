stack=[]
s=input()
ans=True
for i in s:
    if i=="(" or i=="{" or i=="[":
        stack.append(i)
    else:
        if not stack:
            ans=False
            break
        top=stack.pop()
        if i=="}" and top!="{":
            ans=False
            break
        elif i=="]" and top!="[":
            ans=False
            break
        elif i==")" and top!="(":
            ans=False
            break
if stack:
    ans=False
print(ans)
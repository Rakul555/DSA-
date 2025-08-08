str1="( A + B ) * C - D"
ans=""
stack=[]
pre = {"+": 1, "-": 1, "*" :2, "/" :2, "^": 3}
for i in str1:
    if i==" ":
        continue
    if i.isalpha():
        ans+=i
    elif i=="(":
        stack.append(i)
    elif i==")":
        while stack and stack[-1]!="(":
            val=stack.pop()
            ans+=val
        stack.pop()
    elif i in pre:
            while stack and stack[-1]!="("and pre[stack[-1]]>=pre[i]:
                val=stack.pop()
                ans+=val
            stack.append(i)
while stack and stack[-1] in pre:
    ans+=stack.pop()
print(ans)
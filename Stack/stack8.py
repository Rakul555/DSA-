str1=["2","1","+","3","*"]
stack=[]
for i in str1:
    if i==" ":
        continue
    if i=="+":
        val1=stack.pop()
        val2=stack.pop()
        stack.append(int(val2)+int(val1))
    elif i=="*":
        val1=stack.pop()
        val2=stack.pop()
        stack.append(int(val2) * int(val1))
    elif i=="/":
        val1 = stack.pop()
        val2 = stack.pop()
        stack.append(int(val2) / int(val1))
    elif i=="-":
        val1 = stack.pop()
        val2 = stack.pop()
        stack.append(int(val2) - int(val1))
    else:
        stack.append(i)
print(stack.pop())

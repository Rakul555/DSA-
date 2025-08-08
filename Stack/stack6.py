str1="(a+b)"
stack=[]
opp=False
top=""
for i in str1:
    if i==")":
        top=stack.pop()
        opp=False
        while top!="(":
            if top in "+*/-":
                opp=True
            top=stack.pop()
        if not opp:
            print(opp)
            break
    else:
        stack.append(i)
if opp:
    print(opp)
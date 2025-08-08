n=int(input())#Spiral Matrix
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        num=int(input())
        row.append(num)
    matrix.append(row)
res=[]
top=0
bot=n-1
rig=m-1
lef=0
while(top<=bot and lef<=rig):
    for i in range(top,)
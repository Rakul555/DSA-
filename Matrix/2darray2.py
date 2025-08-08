n=int(input())#Column wise sum
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        num=int(input())
        row.append(num)
    matrix.append(row)

for i in range(m):
    num=0
    for j in range(n):
       num+=matrix[j][i]
    print(num)




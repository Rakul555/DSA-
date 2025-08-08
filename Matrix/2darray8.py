n=int(input())#Replacing the element withh the sum of the neighbours
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        row.append(int(input()))
    matrix.append(row)
for i in range(n):
    for j in range(m):
        total=0
        if(i-1)>=0:
            total+=matrix[i-1][j]
        if(j-1)>=0:
            total+=matrix[i][j-1]
        if(i+1)<n:
            total+=matrix[i+1][j]
        if(j+1)<m:
            total+=matrix[i][j+1]
        print(total)
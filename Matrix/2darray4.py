n=int(input())#Sum of the diagonals
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        num=int(input())
        row.append(num)
    matrix.append(row)
sum=0
for i in range(n):
    for j in range(m):
        if(i==j):
            sum+=(matrix[i][j])
print(sum)
sum=0
for i in range(n):
    for j in range(m):
        if(j==n-i-1):
            sum+=(matrix[i][j])
print(sum)
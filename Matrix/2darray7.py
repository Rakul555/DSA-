n=int(input())#Replacing the digonals
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        row.append(int(input()))
    matrix.append(row)
    swaps=0
for i in range(n):
    for j in range(m):
        if(i==j):
            matrix[i][j],matrix[i][n-i-1]=matrix[i][n-i-1],matrix[i][j]

print(matrix)
n=int(input())##Diagonal traversal
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        row.append(int(input()))
    matrix.append(row)
i=0
j=0
while(i<n or j<m):
    if(i==j):
        print(matrix[i][j])
        j=j+1
    elif(i>j and i+1<n):
        i=i+1
    elif(j>i and j+1<m):
        j=j+1
    else:
        i=i+1
    if (not (i < n and j < m) and(j+1<m or i+1<n)):
        break
    while(i<n and j>=0):
        print(matrix[i][j])
        print("Loop1")
        i=i+1
        j=j-1
    i = i - 1
    j = j + 1
    if (i > j and i+1<n):
        i = i + 1
    else:
        j = j + 1
    if (not (i < n and j< m)and(j+1<m or i+1<n)):
        break
    while (j<m and i>=0):
        print(matrix[i][j])
        print("Loop2")
        i = i - 1
        j = j + 1
    i = i + 1
    j = j - 1
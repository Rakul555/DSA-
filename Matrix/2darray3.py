n=int(input())#Transpose of the array
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        num=int(input())
        row.append(num)
    matrix.append(row)

print("Original Matrix")
for i in range(n):
    row=[]
    for j in range(m):
        num=matrix[i][j]
        row.append(num)
    print(row)
print("Traversed Matrix")
for j in range(m):
    a=[]
    for i in range(n):
        a.append(matrix[i][j])
    print(a)
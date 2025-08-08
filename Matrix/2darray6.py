n=int(input())#Symmentric matrix or not
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        row.append(int(input()))
    matrix.append(row)
matrix2=[]
for j in range(m):
    row=[]
    for k in range(n):
        row.append(matrix[k][j])
    matrix2.append(row)
if(matrix==matrix2):
    print("The matrix is symmentric ")
else:
    print("The matrix is not symmetric")
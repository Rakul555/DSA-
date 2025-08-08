n=int(input())#Reverse each row in array
m=int(input())
matrix=[]
for i in range(n):
    row=[]
    for j in range(m):
        num=int(input())
        row.append(num)
    matrix.append(row[::-1])
print(matrix)
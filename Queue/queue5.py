from collections import deque
str1=input()
dict1=[0]*26
q=deque()
for i in str1:
    ind=ord(i)-ord('a')
    dict1[ind]+=1
    q.append(i)
    while q and dict1[ord(q[0])-ord('a')]>1:
        q.popleft()
    if q:
        print(q[0],end=" ")
    else:
        print("-1",end=" ")
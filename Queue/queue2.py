from collections import deque
str1="malayalam"
q=deque()
str2=""
for i in str1:
    q.append(i)
while q:
    str2+=(q.popleft())
print(str2)
print(str1==str2)
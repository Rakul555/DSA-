str1="aabbcabc"
p="abc"
r=0
curr=""
val=0
for r in range(len(p)):
    curr+=str1[r]
if sorted(p)==sorted(curr):
    val+=1
for r in range(len(p),len(str1)):
    curr=curr[1:]
    curr+=str1[r]
    if sorted(p) == sorted(curr):
        val += 1
print(val)
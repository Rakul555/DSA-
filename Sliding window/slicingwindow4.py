str1="aabbcc"
k=2
dict1={}
l=0
r=0
max_sum=0
for r in range(len(str1)):
    dict1[str1[r]]=dict1.get(str1[r],0)+1
    while len(dict1)>k:
        dict1[str1[l]]-=1
        if dict1[str1[l]]==0:
            del dict1[str1[l]]
        l+=1
    if len(dict1)==k:
        max_sum=max(max_sum,r-l+1)
print(max_sum)

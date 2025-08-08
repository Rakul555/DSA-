str1="aabbcc"
k=2
dict1={}
r=0
l=0
max1=0
for r in range(len(str1)):
    dict1[str1[r]]=dict1.get(str1[r],0)+1
    while len(dict1)>k:
        dict1[str1[l]]-=1
        if dict1[str1[l]]==0:
            del dict1[str1[l]]
        l=l+1
    max1=max(max1,r-l+1)
print(max1)
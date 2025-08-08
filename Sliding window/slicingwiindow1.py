str1="bbbaabaabbc"
l=0
r=0
max1=0
while(r<len(str1)):
    subarr=str1[l:r]
    set1=set(subarr)
    if list(sorted(subarr))==list(sorted(set1)):
        max1=max(max1,len(subarr))
        r+=1
    else:
        l=l+1
        r=l
print(max1)
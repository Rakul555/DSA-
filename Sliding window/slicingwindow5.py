arr=[12, 1, 7, 8, 15, 30, 16, 28]
k=35
r=0
l=0
curr_sum=0
min1=1000000
for r in range(len(arr)):
    curr_sum+=arr[r]
    while curr_sum>=k:
        min1=min(min1,r-l+1)
        curr_sum-=arr[l]
        l+=1
print(min1)





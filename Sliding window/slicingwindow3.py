arr=[1,2,3,4,5,6]
k=6
r=0
l=0
curr_sum=0
max_sum=0
for r in range(len(arr)):
    curr_sum+=arr[r]
    while curr_sum>k and l<=r:
        curr_sum-=arr[l]
        l=l+1
    if curr_sum==k:
        max_sum=max(max_sum,r-l+1)
print(max_sum)
arr=[1,2,3,4,5]
k=3
curr_sum=0
l=0
for r in range(k):
    curr_sum+=arr[r]
max_sum=curr_sum
for r in range(k,len(arr)):
    curr_sum+=arr[r]
    curr_sum-=arr[l]
    max_sum=max(max_sum,curr_sum)
    l=l+1
print(max_sum)

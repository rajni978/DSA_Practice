# Sum and Average of array elements. (Input: [1, 2, 3, 4, 5] | Output: Sum = 15, Avg = 3.0)
arr = list(map(int,input().split()))
sum =0
for i in range(len(arr)):
    sum+=arr[i]
avg=sum/len(arr)
print(avg)
print(sum)    

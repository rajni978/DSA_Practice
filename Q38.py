# Second largest element without sorting. (Input: [12, 35, 1, 10, 34, 1] | Output: 34)
arr= list(map(int,input().split()))
large=float("-inf")
sec_large=float("-inf")
for i in range(len(arr)):
    if arr[i]>large:
        sec_large= large

        large= arr[i]
    if arr[i]>=sec_large   and arr[i]<large:
        sec_large=arr[i]
print(sec_large)        


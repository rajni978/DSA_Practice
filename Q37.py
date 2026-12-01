# Maximum and minimum elements. (Input: [4, 9, 1, 7, 3] | Output: Max = 9, Min = 1)
arr = list(map(int,input().split()))
large= float("-inf")
small=float("inf")
for i in range(len(arr)):
    if arr[i]>large:
        large=arr[i]
    if arr[i]<small:
        small= arr[i]
print(large,small)            
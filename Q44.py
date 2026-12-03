# Delete element at index K. (Input: arr = [10, 20, 30, 40], K = 1 | Output: [10, 30, 40])
arr= list(map(int,input().split()))
k = int(input())
for i in range(len(arr)):
    if i==k:
        arr.remove(arr[k])
print(arr)        
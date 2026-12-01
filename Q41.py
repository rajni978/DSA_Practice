# Reverse an array in-place. (Input: [1, 2, 3, 4] | Output: [4, 3, 2, 1])
arr = list(map(int,input().split()))

for i in range(len(arr)-1,-1,-1):
    print(arr[i],end=" ") 

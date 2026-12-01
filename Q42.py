# Copy one array to another. (Input: [10, 20, 30] | Output: [10, 20, 30])
arr = list(map(int,input().split()))
copy=[]
for i in range(len(arr)):
    copy.append(arr[i])
print(copy)    

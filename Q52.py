# Insertion Sort implementation. (Input: [12, 11, 13, 5, 6] | Output: [5, 6, 11, 12, 13])
arr = list(map(int,input().split()))
n = len(arr)
for i in range(1,n):
    key = arr[i]
    j = i-1


    while j>=0 and arr[j]>key:
        arr[j+1]= arr[j]
        j-=1
    arr[j+1]=key  
print(arr)      

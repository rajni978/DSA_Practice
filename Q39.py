# Count even and odd integers in array. (Input: [1, 2, 3, 4, 5, 6] | Output: Even = 3, Odd = 3)
arr = list(map(int,input().split()))
even = 0
odd=0
for i in range(len(arr)):
    if arr[i]%2 ==0:
        even+=1
    else:
        odd+=1
print(even,odd)        


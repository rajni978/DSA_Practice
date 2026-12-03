# Linear Search for element X. (Input: arr = [4, 2, 7, 1], X = 7 | Output: Index 2; X = 5 | Output: -1)
arr= list(map(int,input().split()))
x= int(input())
found=False
for i in range(len(arr)):
    if arr[i]==x:
        found=True
        index=i
        break
if found:
    print(i)
else:
    print(-1)    

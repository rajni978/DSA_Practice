# Binary Search on sorted array. (Input: arr = [1, 3, 5, 7, 9], target = 7 | Output: Index 3)
arr= list(map(int,input().split()))
target=int(input())

left=0
right=len(arr)-1

found=False
while left<=right:
    mid=(left+right)//2
    if target==arr[mid]:
        index=mid
        found=True
        break
    elif target>arr[mid]:
        left= mid+1
    else:
        right= mid-1
if (found):
    print(index)
else:
    print(-1)            





    


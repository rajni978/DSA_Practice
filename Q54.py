# Right rotate array by K positions. (Input: arr = [1, 2, 3, 4, 5], K = 2 | Output: [4, 5, 1, 2, 3])
arr= list(map(int,input().split()))
k = int(input())
n = len(arr)
if k>n:
    k=k%n

temp=[]
for i in range(n-k,n):
    temp.append(arr[i])

for i in range(n-k-1,-1,-1):
    arr[i+k]=arr[i]

for i in range(k):
    arr[i]=temp[i]
print(arr)    



 
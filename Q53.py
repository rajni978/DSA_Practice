# Left rotate array by K positions. (Input: arr = [1, 2, 3, 4, 5], K = 2 | Output: [3, 4, 5, 1, 2])
arr = list(map(int,input().split()))
k= int(input())
n = len(arr)

k=k%n
temp=[]
for i in range(k):
    temp.append(arr[i])
for i in range(k,n):
    arr[i-k] =arr[i]
for i in range(k):
    arr[n-k+i]=temp[i]
print(arr)          
    


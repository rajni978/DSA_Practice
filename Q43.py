# Insert element X at index K. (Input: arr = [1, 2, 4, 5], X = 3, K = 2 | Output: [1, 2, 3, 4, 5])
arr = list(map(int,input().split()))
X= int(input())
K= int(input())
arr.append(0)
for i in range(len(arr)-1,K,-1):
    arr[i]=arr[i-1]
arr[K]=X 

print(arr)                 
# Print unique elements in array. (Input: [1, 2, 2, 3, 4, 4] | Output: [1, 3])
arr = list(map(int,input().split()))
uniq=[]
freq={}
for i in arr:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
for i in range(len(arr)) :
    if freq[arr[i]]==1:
        uniq.append(arr[i]) 
print(uniq)                  
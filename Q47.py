# Remove duplicates from sorted array in-place. (Input: [1, 1, 2, 2, 3] | Output: Length = 3, arr = [1, 2, 3])
arr = list(map(int,input().split()))
freq={}
for i in arr:
    if i not in freq:
        freq[i]=1
dup=list(freq.keys())
print(dup) 
print(len(dup))       

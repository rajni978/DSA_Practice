# Sum of series 1 + 1/2 + 1/3 + ... + 1/N. (Input: N = 3 | Output: 1.8333)
n = int(input())
total=0
for i in range(1,n+1):
    total+=1/i
print(total)
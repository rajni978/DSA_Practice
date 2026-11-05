# Sum of all even numbers from 1 to N. (Input: N = 6 | Output: 12)
n = int(input())
sum =0
for i in range(1,n+1):
    if i%2==0:
        sum+=i
print(sum)        
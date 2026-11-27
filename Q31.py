# Print Nth Fibonacci number. (Input: N = 7 | Output: 13)
n = int(input())
a = 1
b=1
for i in range(2,n):
    c = a+b
    a=b
    b=c
print(b)
 
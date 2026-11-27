# Fibonacci series up to N terms. (Input: N = 6 | Output: 0, 1, 1, 2, 3, 5)

n = int(input())
a = 0
b=1
print(a,end=" ")
print(b,end=" ")
for i in range(2,n):
    c = a+b 
    print(c,end=" ")
    a=b
    b=c

    
 



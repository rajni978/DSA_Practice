# Collatz sequence starting at N. (Input: N = 6 | Output: 6, 3, 10, 5, 16, 8, 4, 2, 1)
n = int(input())
print(n,end=" ")
while n !=1:
    if n%2==0:
        print(n//2,end=" ")
        n=n//2
    else:
        print(n*3+1,end=" ")
        n=n*3+1    

              
    




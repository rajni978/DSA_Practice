# Hourglass star pattern of size N. (Input: N = 3 | Output: ***** \n  ***  \n   *   \n  ***  \n *****)
n = int(input())
for i in range(n,0,-1):
    star=2*i-1
    space = n-i
    print(" "*space+"*"*star)
for i in range(2,n+1):
    star=2*i-1
    space = n-i
    print(" "*space+"*"*star)
print()

    

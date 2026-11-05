# Diamond star pattern of height 2N-1. (Input: N = 3 | Output:   *   \n  ***  \n ***** \n  ***  \n   *   )
n = int(input())
for i in range(1,n):
    star = 2*i-1
    space= n-i
    print(" "*space+"*"*star, end="")
    print()
for  i in range(n,0,-1):
    star = 2 *i-1 
    space= n-i 
    print(" "*space+"*"*star,end="")
    print() 
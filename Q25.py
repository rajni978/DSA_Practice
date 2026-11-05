# Diamond star pattern of height 2N-1. (Input: N = 3 | Output:   *   \n  ***  \n ***** \n  ***  \n   *   )
n = int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
     

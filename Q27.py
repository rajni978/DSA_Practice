# Pascal's Triangle up to N rows. (Input: N = 4 | Output: [1], [1,1], [1,2,1], [1,3,3,1])
n = int(input())

for i in range(1,n):
    sum =0
    for j in range(1,i+1):
        if j ==1:
            print(1,end="")
        elif j == i:
            print(1,end="")
        else:
            sum = j[0]+j[i]
            print(sum,end="")
    print()                
          
     
# Floyd's Triangle of height N. (Input: N = 3 | Output: 1 \n 2 3 \n 4 5 6)
n = int(input())
num =1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end="")
        num+=1 
        
    print()    
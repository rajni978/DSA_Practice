# Count positive, negative, and zero elements. (Input: [-1, 2, 0, -3, 5, 0] | Output: Pos = 2, Neg = 2, Zero = 2)
arr= list(map(int,input().split()))
pos=0
neg=0
zero=0
for i in arr:
    if i>0:
        pos+=1
    elif i<0:
        neg+=1
    else:
        zero+=1
print(pos,neg,zero)                
# Check if a number is Prime. (Input: N = 17 | Output: Prime; Input: N = 15 | Output: Not Prime)
n = int(input())
count =0
for i in range(1,n+1):
    if n%i==0:
        count+=1
if count ==2:
    print("Prime")
else:
    print("Not Prime")            

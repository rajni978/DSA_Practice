# Count digits in an integer. (Input: N = 54321 | Output: 5)
n = int(input())
count=0
while n >0:
    digit = n%10
    count+=1
    n = n//10
print(count)
 



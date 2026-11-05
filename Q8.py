# Reverse an integer. (Input: N = 1234 | Output: 4321)
n = int(input())
rev =0
while n>0:
    digit = n%10
    rev = rev*10+digit
    n = n//10
print(rev)    

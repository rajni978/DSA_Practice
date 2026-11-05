# Sum of digits of a number. (Input: N = 1234 | Output: 10)
n = int(input())

sum=0
while n>0:
    digit = n%10
    sum+=digit
    n = n//10
print(sum)    
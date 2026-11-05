# Check if a number is a Palindrome. (Input: N = 1221 | Output: true; Input: N = 123 | Output: false)
n = int(input())
org = n
rev = 0
while n >0:
    digit = n%10
    rev= rev*10+digit
    n = n//10
if rev == org:
    print("true")
else:
    print("false")    
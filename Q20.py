# Decimal to Binary conversion. (Input: 13 | Output: "1101")
n = int(input())
decimal=""
while n>=1:
    decimal=decimal+str(n%2)
    n=n//2
print(decimal[::-1])    
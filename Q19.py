# Binary to Decimal conversion. (Input: "1101" | Output: 13)
# n = input()
# decimal = int(n,2)
# print(decimal)


n = input()
power = 0
decimal=0

for i in reversed(n):
    decimal+=int(i)*(2**power)
    power+=1
print(decimal)    

# Strong number check (sum of factorials of digits equals number). (Input: 145 | Output: true (1! + 4! + 5! = 145))
n = int(input())
org=n
total=0
while n!=0:
    digit=n%10
    fact=1
    for i in range(1,digit+1):
        fact*=i
    total+=fact    
    n= n//10
print(total==org)     
Q
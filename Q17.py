n  = int(input())
org=n
arm = 0
while n>0:
    digit = n%10
    arm +=digit**3
    n=n//10
if org ==arm:
    print("true")
else:
    print("false")        


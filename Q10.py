# Find the first and last digit of a number. (Input: N = 8243 | Output: First = 8, Last = 3)
n = int(input())
org = n
while n >0:
    digit = n%10
    if n == org:
         print("last =",digit)
    elif n <10:
         print("first =",digit)     
    n = n//10
         
              

   
     

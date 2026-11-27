# Pascal's Triangle up to N rows. (Input: N = 4 | Output: [1], [1,1], [1,2,1], [1,3,3,1])
# n = int(input())
# tri = []
# for i in range(n):
#     row=[]
#     for j in range(i+1):
#         if j ==0 or j ==i:
#             row.append(1)
#         else:
#             val = tri[i-1][j-1]+tri[i-1][j]
#             row.append(val)
#     tri.append(row)
# for row in tri:
#     print(row)  
 
n = int(input())
tri=[]
for i in range(n):
    row=[]
    for j in range(i+1):
        if j ==0 or j ==i:
            row.append(1)
        else:
            val=tri[i-1][j-1]+tri[i-1][j]
            row.append(val)
    tri.append(row)
for row in tri:
    print(row)                    
   


               
          
     
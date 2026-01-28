# for i in range(1,12):  #start value 2 end value 12
#     print(i)

# for i in range(4):  # automatically take (0,4)
#     print(i)

# l=[3,2,43,4,53,3234,4]     #list
# for i in l:
#     print(i)

# n=(23,434,232)     #touple
# for i in n:
#     print(n)

# s="nihal"
# for i in s:
#     print(s)

# # for loop with else

# l=[2,4,5]

# for item in l:
#     print(item)

# else:
#     print("program is done")

# for i in range(20,10,-2):
#     print(i)

# for animal in ['cat','dog']:
#         print(animal)

# for key in{'1:nihal','2:rajesh'}:
#         print(key)

i=1

while i<=3: 
    j=1
    while j<=3:
        k=1
        while k<=3:
         if i==j or j==k or k==i:
            k+=1
            continue
         else:
            print(i,j,k)
        k+=1
    j+=1
i+=1    

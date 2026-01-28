# n=int(input("Enter number : "))
# for i in range(n):
#     for j in range(i+1):
#         print("*",end="") 

#     print()

# n=int(input("Enter number : "))   reverse 
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*",end="") 
#     print()


#   *
#  ***
# *****
# n=int(input("Enter number : "))
# for i in range(1,n+1):
#     print(" "* (n-i),end="") #we need 2 space before * so n-i = 3-1=2
#     print("*"* (2*i-1),end="")  #2*1-1= 1star print , 2*2-1= 3star print , ... 
#     print("")

# n=int(input("Enter number : "))
# for i in range(0,n+1):
#     print(" "* (n-i),end="") #we need 2 space before * so n-i = 3-1=2
#     print("*"* (1*i-1),end="")  #2*1-1= 1star print , 2*2-1= 3star print , ... 
#     print("")

name=input("Enter string : ")  #my name is nihal
c=0
m=0
len=len(name)

for i in range(len):
    if name[i] != " ":
        c+=1
    else:
        if m<c :
            m=c
            c=0
        else:
            c=0
    
if m<c:
    m=c
    print(m)
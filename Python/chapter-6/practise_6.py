# 1 
# n=int(input("Enter number : "))

# for i in range(1,11):
#     print(f"{n} X {i} = {n*i}")


# 2
# l=["nihal","parth","rathod","neel"]
# for name in l:
#     if(name.startswith("n")):
#         print(f"hello {name}")

# 3
# n=int(input("Enter number : "))

# i=1
# while(i<11):
#      print(f"{n} X {i} = {n*i}")
#      i=i+1

# 4 .number is prime or not
# n=int(input("Enter number : "))
# for i in range(2,n):
#      if(n%i)==0:
#           print("number is not prime")
#           break
#      else:
#           print("number is prime")

# # 5 sum of number 
# n=int(input("Enter number : "))
# i=1
# sum=0
# while(i<=n):
#     sum+=i
#     i+=1
# print(sum)

# 6 factoria l of given number

# n=int(input("Enter number : "))
# product=1

# for i in range(1,n+1):
#     product=product*i

# print(f"factorial of {n} is {product}")

# 7 star pattern
#   *
#  ***
# *****

# n=int(input("Enter number : "))
# for i in range(1,n+1):
#     print(" "* (n-i),end="") #we need 2 space before * so n-i = 3-1=2
#     print("*"* (2*i-1),end="")  #2*1-1= 1star print , 2*2-1= 3star print , ... 
#     print("")

#8 
# n=int(input("Enter number : "))
# for i in range(n):
#     for j in range(i+1):
#         print("*",end="") 
#     print()

# 9

#n=int(input("Enter number : "))

# for i in range(1,n+1):
#     if(i==1 or i==n):
#         print("*"* n , end="")
#     else:
#         print("*",end="") #for not break line
#         print(" "*(n-2),end="") #5-2=3space
#         print("*",end="")
#     print()

#10 reverse table 

# n=int(input("Enter number : "))

# for i in range(1,11):
#     print(f"{n} X {11-i} = {n*{11-i}}")

n = int(input("Enter number: "))

for i in range(1, 11):
    print(f"{n} X {11-i} = {n * (11-i)}")



        

  









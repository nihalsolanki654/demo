# 1. find greater from 4 number 

# a=int(input("Enter number 1 : "))
# b=int(input("Enter number 2 : "))
# c=int(input("Enter number 3 : "))
# d=int(input("Enter number 4 : "))

# if(a>b and a>c and a>d):
#     print("number 1 is greater ",a)

# elif(b>c and b>d):
#     print("number 2 is greater ",b)

# elif(c>d):
#     print("number 3 is grester",c)

# else: 
#     print("number 4 is greater",d)

# # 2.student pass or fail

# a=int(input("enter sub 1 mark : "))
# b=int(input("enter sub 2 mark : "))
# c=int(input("enter sub 3 mark : "))

# tot_per=(100*(a+b+c))/300

# if(tot_per>40 and a>33 and b>33 and c>33):
#     print("you are pass",tot_per,"%")
# else:
#     print("your are fail",tot_per,"%")

# 3. give spam commnt is there is following keyword

# p1="make e lot of money"
# p2="buy now"
# p3="subscribe"
# p4="click this"

# message=input("Enter your comment : ")

# if(p1 in message or p2 in message or p3 in message or p4 in message):
#     print("this is spam comment")
# else:
#     print("this comment is not spam")

# 4.name of length is greater than 10 or not

# username=input("Enter your name : ")

# if(len(username)<10):
#     print("username contain less than 10 char")
# else:
#     print("username contain more than 10 char")

# 5.

# list=["harry","nihal","parth"]

# name=input("enter your name : ")

# if(name in list):
#     print("your name is in the list")
# else:
#     print("your name is not in list")


# 6.grade

marks=int(input("enter your mark : "))

if(marks<=100 and marks>=90):
    grade="Ex"
elif(marks<90 and marks>=80):
    grade="a"
elif(marks<80 and marks>=70):
    grade="b"
elif(marks<70 and marks>=60):
    grade="c"
elif(marks<60 and marks>=50):
    grade="d"
else:
    grade="fail"

print("your grade is : ",grade)
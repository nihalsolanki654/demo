# student mark , >75 a , >60 b , 40> c , <40 fail.print
# ig age <18 20% dis , 18-60 0% dis , >60 50% dis
 

# m1=int(input("Enter sub mark : "))

# if(m1>75):
#     print("grade A ")
# elif(m1<75 and m1>60):
#     print("grade B")
# elif(m1<60 and m1>40):
#     print("grade C")
# else:
#     print("FAIL")

age=int(input("enter age : "))
tic=int(input("enter price : "))

if(age<18):
    d=(tic*20)/100
    a=tic-d
    print("your ticket price is : ",a)

elif(age>18 and age<60):
    print("your ticket price is : ",tic)

else:
    d=(tic*50)/100
    a=tic-d
    print("Your ticket price is : ",a)


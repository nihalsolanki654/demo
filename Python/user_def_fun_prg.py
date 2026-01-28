def electricity_bill(n):
    if n <= 500:
        print("Your bill is: ", n * 5)
    elif n > 500 and n <= 700:
        print("Your bill is: ", n * 10)
    elif n > 700 and n <= 1000:
        print("Your bill is: ", n * 15)
    else:
        print("Your bill is: ", n * 20)

def instruction():
    print("...your payment is recieved thank you...")

for i in range(1):
    a = input("Enter customer name: ")
    n = int(input("Enter the unit of electricity bill: "))
    electricity_bill(n)
    instruction()

marks={
    "nihal":32,
    "parth":45,
    "meet":67
}   

# 1.keys method
# print(marks.keys())     #nihal , parth , meet

# 2.items
# print(marks.items())

# 3.values
# print(marks.values())   #32,45,67

# 4.update method
# marks.update({"nihal" : 99 , "rathod" : 98})  #update and add
# print(marks)

# 5.get method
print(marks.get("nihal"))  #32
print(marks["nihal"])      #32

# print(marks.get("nihal2"))  #output : none
# print(marks["nihal2"])      #generate error

# 6. delete elements

del marks['nihal']
print(marks)

marks.pop('parth')
print(marks)

# 7.mergind dictonary

a={
    "a":1,
    "b":2,
    "c":3
}
b={
    "d":4,
    "e":5,
    "f":6
}

c=a | b
print(c)

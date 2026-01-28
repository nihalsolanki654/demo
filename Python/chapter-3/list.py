# string = ["nihal ", "apple" , "rohn" , "thar"]
# print(string[0],string[3])
# print(string[1:3])

# string[0]="parth"
# print(string[0])          # change the value of index-0

# # list methods

# #append method
# string.append("meet")  #add new items in index
# print(string)         

# #sort method
# l1=[11,23,43,34,65,76,44]
# l1.sort()
# print(l1)

# #reverse method
# l1.reverse()
# print(l1)

# #list method
# l2=l1.count(1)
# print(l2)

# #insert method.....................................
# l1.insert(2,2222)  #after 2 index it add value(2 is after position and 2222 is value)
# print(l1)

# #pop method..........................
# print(l1.pop(0))
# print(l1)

# animal = ["dog","cat","cow","jenish"]
# ages = [10,12,11,13,14,15]
# print(animal[1:3])
# print(ages[3:])

# animal=["dog","cat",'cow']

# animal[2]="monkey"
# print(animal)

# list1=[1,2,3,]
# list2=[4,5,6]
# list3=list1+list2+[7,8,9]
# print(list3)

# s = "hello"
# lst = list(s)
# print(lst) 

# name=print(list('africa'))

# #aliasing............................................
# list1=[1,2,3,4]
# list2=list1
# list2[1]=10
# print(list1,list2)

# # cloning......................................
# import copy

# a = [1, 2, 3, 4]
# b = copy.copy(a)  # Shallow copy
# c = copy.deepcopy(a)  # Deep copy

# b[0] = 100
# c[0] = 99

# print(a)  # Output: [1, 2, [3, 4]]
# print(b)  # Output: [99, 2, [3, 4]]  # b is a shallow copy; changes are independent of a
# print(c)  # Output: [1, 2, [99, 4]]  # c

# #searching.................................
# letter=['nihal']
# target="h"

# if target in letter:
#     print(f"found")
# else:
#     print(f"not")

#     sentence = "solanki nihal"

# # Letter to search for
# search_letter = "s"

# # Using 'in' operator to check if the letter exists in the string
# if search_letter in sentence:
#     print(f"'{search_letter}' found in the sentence.")
# else:
#     print(f"'{search_letter}' not found in the sentence.")

#identity............................................
# list1=[10,20,30,40,50]
# list2=[10,20,30,40,50]
# list3=list2

# print(list1 is list2)
# print(list1 is not list2)
# print(list3 is list2)

#comparison.....................
# a=[1,2,3,4]
# b=[10,2,3]
# print(a<b)

# fruits = ["apple", "banana", "cherry"]
# popped_fruit = fruits.pop(1)
# print(popped_fruit)
# print(fruits)

# fruits = ['apple', 'banana', 'cherry']
# fruits_copy = fruits.copy()
# print(fruits_copy)  # Output: ['apple', 'banana', 'cherry']

# words = ['Hello', 'world']
# sep=' : '.join(words)
# print(sep)
# print(words)

msg='www.kicit.com'
ch=list(msg[:3])
print(ch)



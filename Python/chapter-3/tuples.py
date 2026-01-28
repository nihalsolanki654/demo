# # we can not change value of touple 

# a=(1,2,3,4,5)  #class touple
# print(type(a))

# b=()            #class touple
# print(type(b))
      
# c=(1)           #class int 
# print(type(c))

# d=(1,)           #class touple
# print(type(d))

# e=(1,456,False,"nihal",12.33,1)       #class touple
# print(type(e))

# # operation with touple from chatgpt

# # 1.access elements
# print(a[0])

# # 2.iteration over touple
# for item in a:print(item)  #seperate output

# # 3.concatinate touple
# touple=a+e
# print(touple)

# # 4.repeating touple
# touple=a*2  #(for how mant times you want to repeat)
# print(touple)

# # 5.unpacking touple
# touple1=(1,2,3)
# a,b,c=touple1
# print(a,b,c)

# # 6.length of touple 
# print(len(touple1))

# tpl=('nihal',12,12.34)
# # print(tpl[1],"and55",tpl[2])

# name=('nihal','yash','meet','parth','pratik','raj')
# print(name[:3])

# name=('nihal','yash','meet','parth','pratik','raj')
# # print(name[3:])

# i=0
# while i < len(name):
#     print(name[i])
# #     i+=1

# for n in name:
#     print(n)

# tpl=(10,20,30,40,50)
# for index,n in enumerate(tpl):
#     print(index,n)

# change the value of tuple:
# s=([1,2,3,4])
# print(s)
# s[1]=45
# print(s)

# name = ('nihal', 'yash', 'meet', 'parth', 'pratik')
# #index_meet = name.index('meet')
# print(name.index('meet')) 

# a=(1,2,3,4,5)
# b=(6,7,8,9,10)
# c=(a,b)
# print(c[1][1],c[1][2])

# #embeded in another tuple
# a=(1,2,3,4,5)
# b=(*a,6,7,8)
# print(b)

from operator import itemgetter

people = [
    ('Alice', 30, 165),
    ('Bob', 25, 175),
    ('Charlie', 35, 170)
]

# Sort by age (second element)
sorted_people = sorted(people, key=itemgetter(0))
print(people)
print(sorted_people)
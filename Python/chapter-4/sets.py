# # s={} #empty dictionary

# # e=set()  #dont use s={} as it will create an empty dictionary

# # s={1,23,4,145}
# # print(s)

# # print(len(s))
# # # methods of sets

# # # 1. add
# # s.add(266)
# # print(s,type(s))

# # # 2.remove
# # s.remove(1)
# # print(s)

# # # 3.Union 

# # s1={1,2,3}
# # s2={4,5,6,2}
# # print(s1.union(s2))

# # # 4.intersection
# # #print(s1.intersection(s2))  #common in both

# # # a=set()
# # # print(type(a))
# # # a={1,2,3,4}
# # # print(type(a))

# # a=[1,1,1,1,1]
# # b=(1,1,1,1,1)
# # c={1,1,1,1,1}
# # print(a)
# # # print(b)
# # # print(c)

# # a={2,3,5,4,1}
# # b={4,5,3,2,1}
# # print(a)
# # print(b)

# # #set of string   .... run 
# # a={'nihal','solanki'}
# # print(a)

# # #set of tuples  ....  run
# # b={(1,2,3),(4,5,6)}
# # print(b)

# # #set of list   ... error 
# # c={[1,2,3],[6,5,4]}
# # print(c)

# s={12,15,13,26,22,16,17}
# for ele in s:
#     print(ele)

name = 'python'

if name == 'java' or 'css' or 'html':
    print("Login")
else:
    print("error")

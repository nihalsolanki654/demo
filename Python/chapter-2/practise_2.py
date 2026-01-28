# # 1.input your name and give message
# name = input("enter your name : ")
# print("good morning" , name , "how are you")
# # print("good afternoone {name} how are you") #false
# print(f"good afternoone {name} how are you") #true

# 2. change the name and date

# letter = '''dear<|name|> ,
# you are selected!
# <|date|>'''          

# print(letter.replace("<|name|>"," nihal").replace("<|date|>","12-may-2020"))


# 3 find the double space

name="hello my name is nihal solanki"
print(name.find("hello"))  #is there is any common name or space it return any possitive nuber is does not have common name or space then it return minus value

# 4. convert single space to double space
print(name.replace(" " , "  ")) 

# 5. formate the letter using escape sequence character like \n \t 


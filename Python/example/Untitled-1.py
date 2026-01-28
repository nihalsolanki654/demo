# Normal Unicode string in Python 3 (this is the default behavior)
''' name = "nihal292084"
print(name)

# Encode the string to UTF-8 bytes
encoded_name = name.encode('utf-8')
print(encoded_name)  # This will print the encoded bytes

# Decode the UTF-8 bytes back to a Unicode string
decoded_name = encoded_name.decode('utf-8')
print(decoded_name)  # This will print the original name in Unicode 

name="nihAl solanki"
print(name.capitalize())

text=name.center(20)
print(f"'{text}'")

text="nihal solnaki nihal s"
print(text.count("nihal"))
text_count=text.count("nihal",0,10)
print(f"nihal appears {text_count} times in the text")

# String with tabs
text = "Nihal\tSolanki\tis\tlearning\tsPython."
expanded_text = text.expandtabs(16)
print(expanded_text)

name=['nihal','parth','raj']
print(name)

text=" , ".join(name)
print(text)

text = "Nihal"

# Right-align the string to width 10
result = text.rjust(10)

# Print the result
print(f"'{result}'")  # Output: '     Nihal'
print(result)

text = "Hello world, welcome to the world of Python."
index = text.find("world")
print(index)  # Output: 25
text = "Hello world, welcome to the world of Python."
index = text.find("world", 0, 20)
print(index)  # Output: 6

text = "Python programming"
index = text.rindex("Java")  # This will raise a ValueError

text="nihal solanki s"
print(text.split("\n"))

text = "Hello\nWorld\nPython"
print(text)
lines = text.splitlines()
print(lines)  # Output: ['Hello', 'World', 'Python']

file_content = """Line 1
Line 2
Line 3"""

lines = file_content.splitlines()
for line in lines:
    print(line) '''

text="Hello world"
print(text.startswith("hello")) 




text = "hello python"
name = "prashant savita"
number = "12345"
space = "   Hello Python   "

# 1. Case Conversion Methods
print("UPPER:", text.upper())
print("LOWER:", text.lower())
print("CAPITALIZE:", text.capitalize())
print("TITLE:", name.title())
print("SWAPCASE:", text.swapcase())

# 2. Searching Methods
print("FIND:", text.find("python"))
print("INDEX:", text.index("python"))
print("COUNT:", text.count("o"))
print("STARTSWITH:", text.startswith("hello"))
print("ENDSWITH:", text.endswith("python"))

# 3. Checking Methods
print("ISALPHA:", "Hello".isalpha())
print("ISDIGIT:", number.isdigit())
print("ISALNUM:", "Hello123".isalnum())
print("ISLOWER:", "hello".islower())
print("ISUPPER:", "HELLO".isupper())
print("ISSPACE:", "   ".isspace())
print("ISTITLE:", "Hello World".istitle())
print("ISDECIMAL:", "123".isdecimal())
print("ISNUMERIC:", "123".isnumeric())
print("ISASCII:", "Hello".isascii())
print("ISIDENTIFIER:", "my_name".isidentifier())
print("ISPRINTABLE:", "Hello".isprintable())

# 4. Removing and Replacing Methods
print("STRIP:", space.strip())
print("LSTRIP:", space.lstrip())
print("RSTRIP:", space.rstrip())
print("REPLACE:", text.replace("hello", "hi"))

# 5. Splitting and Joining Methods
print("SPLIT:", text.split())
print("RSPLIT:", "one-two-three".rsplit("-", 1))
print("SPLITLINES:", "Hello\nPython".splitlines())
print("JOIN:", "-".join(["Hello", "Python"]))
print("PARTITION:", text.partition(" "))
print("RPARTITION:", text.rpartition(" "))

# 6. Formatting Methods
print("CENTER:", text.center(20, "*"))
print("LJUST:", text.ljust(20, "-"))
print("RJUST:", text.rjust(20, "-"))
print("ZFILL:", "123".zfill(6))
print("FORMAT:", "My name is {}".format("Prashant"))
print("FORMAT MAP:", "{name} is learning Python".format_map({"name": "Prashant"}))

# 7. Advanced Methods
print("REMOVEPREFIX:", "Python Programming".removeprefix("Python "))
print("REMOVESUFFIX:", "Python.py".removesuffix(".py"))
print("EXPANDTABS:", "Hello\tPython".expandtabs(4))
print("ENCODE:", "Hello".encode())

# 8. Translation Methods
table = str.maketrans("aeiou", "12345")
print("MAKETRANS / TRANSLATE:", "hello world".translate(table))


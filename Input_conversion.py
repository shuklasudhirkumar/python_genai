# Program demonstrating:

# Taking user input
name = input("Enter your name: ")
age = input("Enter your age: ")
height = input("Enter your height in feet: ")

# Type conversion
age = int(age)          # Convert string to integer
height = float(height)  # Convert string to float

# Different literals
integer_literal = 100
float_literal = 99.99
string_literal = "Python"
boolean_literal = True

# Displaying output
print("\n--- User Details ---")
print("Name:", name)
print("Age:", age)
print("Height:", height)

print("\n--- Type Checking ---")
print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of height:", type(height))

print("\n--- Literals Demonstration ---")
print("Integer Literal:", integer_literal)
print("Float Literal:", float_literal)
print("String Literal:", string_literal)
print("Boolean Literal:", boolean_literal)

# Simple calculation using converted data
birth_year = 2026 - age

print("\n--- Extra Calculation ---")
print(name, "was born around", birth_year)

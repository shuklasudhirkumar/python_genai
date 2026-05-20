text = input("Enter a sentence: ")

print("\nOriginal String:", text)

# ---------------- STRING FUNCTIONS ----------------

# Uppercase
print("\nUppercase:", text.upper())

# Lowercase
print("Lowercase:", text.lower())

# Title Case
print("Title Case:", text.title())

# Capitalize first letter
print("Capitalize:", text.capitalize())

# Length of string
print("Length of String:", len(text))

# Replace word/character
print("Replace 'Python' with 'Programming':",
      text.replace("Python", "Programming"))

# Find a word
print("Position of 'a':", text.find("a"))

# Count occurrences
print("Count of letter 'a':", text.count("a"))

# Check starting and ending
print("Starts with 'H':", text.startswith("H"))
print("Ends with '.':", text.endswith("."))

# Remove spaces
print("After strip():", text.strip())

# Splitting string
words = text.split()
print("Split into List:", words)

# Joining strings
joined_text = "-".join(words)
print("Joined with '-':", joined_text)

# ---------------- STRING SLICING ----------------
print("\n--- String Slicing ---")

print("First 5 characters:", text[:5])
print("Last 5 characters:", text[-5:])
print("Reverse String:", text[::-1])

# ---------------- STRING CHECK FUNCTIONS ----------------
print("\n--- String Checking Functions ---")

sample = "Python123"

print("Is Alphabetic:", sample.isalpha())
print("Is Numeric:", sample.isdigit())
print("Is Alphanumeric:", sample.isalnum())

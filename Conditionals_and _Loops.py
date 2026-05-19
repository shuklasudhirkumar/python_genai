number = int(input("Enter a number: "))

# ---------------- CONDITIONALS ----------------
print("\n--- Conditional Statements ---")

if number > 0:
    print("The number is Positive")
elif number < 0:
    print("The number is Negative")
else:
    print("The number is Zero")

# Checking even or odd
if number % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")


# ---------------- FOR LOOP ----------------
print("\n--- For Loop Demonstration ---")
print("Printing numbers from 1 to 5:")

for i in range(1, 6):
    print(i)


# ---------------- WHILE LOOP ----------------
print("\n--- While Loop Demonstration ---")
count = 1

while count <= 5:
    print("Count:", count)
    count += 1


# ---------------- LOOP CONTROL STATEMENTS ----------------
print("\n--- Break and Continue Demonstration ---")

for i in range(1, 11):

    if i == 5:
        continue   # Skip number 5

    if i == 9:
        break      # Stop loop at 9

    print(i)

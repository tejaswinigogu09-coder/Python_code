
# Program to print multiplication table

# take a number
num = int(input("Enter number: "))

# Using for loop to print table
for i in range(1, 11):

    # Calculating multiplication
    result = num * i

    # Displaying the result
    print(num, "x", i, "=", result)

print("Table printed successfully!")

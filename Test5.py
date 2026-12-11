
# Q1. WAP to print Fibonacci series using function

def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c

fibonacci(7)

# # Output:
# # 0 1 1 2 3 5 8


# Q2. WAP to print factorial using recursion

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

# Output:
# 120

# #Q3. WAP to input 2 numbers and print their sum 

a = int(input("Enter a number:"))
b = int(input("Enter a number:"))

print("Sum:", a+b)


# Output--->
# Enter a number:8
# Enter a number:10
# Sum: 18

# #Q4. WAP to print of square & print its area 

side=int(input("Enter a side:"))
print("Area" , side * side)

# Output
# Enter a side:8
# Area 64

# #Q5. WAP to print 2 floating point numbers and print their average 
a=float(input("Enter a number:"))
b=float(input("Enter a number:"))
print("Average:" , (a+b)/2)

# Output
# Enter a number:10
# Enter a number:5
# Average: 7.5

#Q6. WAP to input 2 int numbers a and b print True if a is greater than or equal to b. 
# if not print false 

a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
print(a>=b)

# Output
# Enter a number:10
# Enter a number:15
# False

# Enter a number:18
# Enter a number:12
# True




# =====================================================
# PYTHON SESSION 2 - PRACTICE QUESTIONS
# Topics: Strings and Conditional Statements
# =====================================================


# Q1. String Length
# Take a string from the user and print its length using len().

Name=input("Enter your Name:")
print("Length of your name:", len(Name))

# Output
# Enter your Name:Chanu
# Length of your name: 5


# Q2. String Indexing
# Take a word from the user and print:
# First character
# Last character
# Third character

Location=input("Enter your Location:")
print("First character:",Location[0])
print("Last character:",Location[-1])
print("Third character:",Location[2])


# Output
# Enter your Location:Jagatsinghtpur
# First character: J
# Last character: r
# Third character: g


# Q3. String Slicing
# Take a string from the user and print:
# First 3 characters
# Last 3 characters
# Reverse of the string

Location=input("Enter your location:")
print("First 3 characters:",Location[:3])
print("Last 3 characters:",Location[-3:])
print("Reverse of string:",Location[::-1])

# Output
# Enter your location:Jagatsinghtpur
# First 3 characters: Jag
# Last 3 characters: pur
# Reverse of string: rupthgnistagaJ


# Q4. String Functions
# Take a string from the user and display:
# Uppercase
# Lowercase
# First letter capitalized
# Replace spaces with "-"

Location=input("Enter your location:")
print("Uppercase:",Location.upper())
print("Lowercase:",Location.lower())
print("First letter capitalized:",Location.capitalize())
print("Replace spaces:",Location.replace(" ","_"))

# OutPut
# Enter your location:Jagatsingh Pur
# Uppercase: JAGATSINGH PUR



# Q5. Palindrome String
# Write a program to check whether a given string
# is a palindrome or not.
# Example: madam -> Palindrome

text=input("Enter a word:")
if text==text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# Output
# Enter a word:pop
# Palindrome
# Enter a word:java
# Not Palindrome
# Lowercase: jagatsingh pur
# First letter capitalized: Jagatsingh pur
# Replace spaces: Jagatsingh_Pur



# Q6. Even or Odd
# Take an integer from the user and check whether
# it is even or odd using if-else.

num=int(input("Enter a number:"))
rem=num%2
if rem==0:
    print("Even")
else:
    print("Odd")
# Output
# Enter a number:10
# Even


# Q7. Positive, Negative or Zero
# Accept a number and check whether it is positive,
# negative or zero using if-elif-else.

num=int(input("Enter a number:"))
if num > 0:
    print("Its positive")
elif num < 0:
    print("Its Negative")
else:
    print("Its Zero")



# Q8. Student Grade Calculator
# Accept marks from the user and display the grade.
#
# 90-100  -> A
# 80-89   -> B
# 70-79   -> C
# 60-69   -> D
# Below 60 -> Fail
#
# Validate marks between 0 and 100.


Result=int(input("Enter your mark:"))
if (Result >= 90) and (Result <=100):
    print("Grade- A")
elif (Result >=80) and (Result <= 89):
    print("Grade- B")
elif (Result>=70) and (Result<=79):
    print("Grade- C")
elif (Result >=60) and (Result<=69):
    print("Grade- D")
else:
    print("Fail")



# Q9. Login Validation
# Create a simple login program.
#
# Correct username: admin
# Correct password: 12345
#
# If both are correct, print "Login Successful".
# Otherwise, print "Invalid Credentials".


name=input("Enter Username:")
pasw=int(input("Enter password:"))
if name=="admin":
    if pasw==12345:
        print("Login Successful")
    else:
        print("Invalid Credentials")
else:
    print("Invalid Credentials")




# Q10. Electricity Bill Calculator
# Accept electricity units and calculate the bill.
#
# 0-100 units    -> Rs. 2 per unit
# 101-200 units -> Rs. 3 per unit
# 201-300 units -> Rs. 5 per unit
# Above 300     -> Rs. 7 per unit
#
# Calculate the bill using slab-wise rates.


units=int(input("Enter electricity units:"))
if units < 0:
    print("Invalid Units")

elif units <= 100:
    bill = units * 2
    print("Total Electricity Bill: Rs.", bill)

elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3
    print("Total Electricity Bill: Rs.", bill)

elif units <= 300:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5
    print("Total Electricity Bill: Rs.", bill)

else:
    bill = (100 * 2) + (100 * 3) + (100 * 5) + (units - 300) * 7
    print("Total Electricity Bill: Rs.", bill)






# =====================================================
# PYTHON SESSION 3 - LIST & TUPLE PRACTICE
# =====================================================



# Q1. Create a List
# Create a list of 5 student names.
# Print the complete list and its length.


# Q2. List Indexing
# Create a list of 5 numbers.
# Print:
# First element
# Last element
# Third element


# Q3. List Slicing
# Create a list of 10 numbers.
# Print:
# First 5 elements
# Last 3 elements
# Reverse the list


# Q4. List Methods
# Create a list of 5 fruits.
# Perform the following operations:
# append()
# insert()
# remove()
# pop()
# sort()
# reverse()
# Print the list after each operation.


# Q5. Sum and Average
# Take 5 numbers from the user and store them
# in a list.
# Calculate and print the sum and average.


# Q6. Find Maximum and Minimum
# Create a list of 5 numbers.
# Find and print the maximum and minimum values
# using max() and min().


# Q7. Remove Duplicates
# Create a list containing duplicate numbers.
# Remove duplicate elements and print the
# updated list.


# Q8. Separate Even and Odd Numbers
# Create a list of 10 numbers.
# Separate even and odd numbers into two lists.
# Print both lists.


# Q9. Tuple Operations
# Create a tuple containing 5 different values.
# Perform the following operations:
# Print the tuple.
# Print its length.
# Access the first and last elements.
# Count an element using count().
# Find an element's position using index().


# Q10. List vs Tuple
# Create one list and one tuple containing
# 5 numbers each.
# Print both.
# Try to modify the second element of both.
# Observe the difference between mutable
# and immutable data types.


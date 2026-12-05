
# # Q1. WAP to print Fibonacci series using function

# def fibonacci(n):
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


# # Q2. WAP to print factorial using recursion

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

# # Output:
# # 120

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

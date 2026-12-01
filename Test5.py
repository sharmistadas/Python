
# Q1. WAP to print the Fibonacci series using functions

def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

n = int(input("Enter number of terms: "))
fibonacci(n)

# Output:
# Enter number of terms: 7
# 0 1 1 2 3 5 8


# Q2. WAP to print the factorial of a number using recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(num))

# Output:
# Enter a number: 5
# Factorial: 120


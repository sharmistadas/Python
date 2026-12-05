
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

# Output:
# 0 1 1 2 3 5 8


# Q2. WAP to print factorial using recursion

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

# Output:
# 120

#Q3. 
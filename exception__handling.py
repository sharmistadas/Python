
# PYTHON EXCEPTION HANDLING
# Scratch to Advanced - Coding Questions with Outputs


# Q1. Handle ZeroDivisionError
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot divide by zero")
# Output: Cannot divide by zero


# Q2. Handle ValueError
try:
    num = int("abc")
except ValueError:
    print("Invalid input")
# Output: Invalid input


# Q3. Handle multiple exceptions
try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(a / b)
except ValueError:
    print("Enter valid numbers")
except ZeroDivisionError:
    print("Cannot divide by zero")
# Input: 10, 0
# Output: Cannot divide by zero


# Q4. Use else and finally
try:
    num = int(input("Enter number: "))
    print("Square:", num ** 2)
except ValueError:
    print("Invalid number")
else:
    print("No exception occurred")
finally:
    print("Program completed")
# Input: 5
# Output:
# Square: 25
# No exception occurred
# Program completed


# Q5. Handle IndexError
try:
    numbers = [10, 20, 30]
    print(numbers[5])
except IndexError:
    print("Index out of range")
# Output: Index out of range


# Q6. Handle KeyError
try:
    student = {"name": "Ravi", "age": 22}
    print(student["marks"])
except KeyError:
    print("Key does not exist")
# Output: Key does not exist


# Q7. Handle TypeError
try:
    print(10 + "20")
except TypeError:
    print("Invalid data types")
# Output: Invalid data types


# Q8. Handle FileNotFoundError
try:
    with open("abc.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
# Output: File not found (if file is missing)


# Q9. Raise an exception
try:
    age = 16
    if age < 18:
        raise ValueError("Age must be 18 or above")
    print("Eligible")
except ValueError as e:
    print(e)
# Output: Age must be 18 or above


# Q10. Custom exception
class InvalidAgeError(Exception):
    pass

try:
    age = 15
    if age < 18:
        raise InvalidAgeError("Invalid age")
    print("Eligible")
except InvalidAgeError as e:
    print(e)
# Output: Invalid age


# Q11. Exception handling in function
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide(10, 2))
print(divide(10, 0))
# Output:
# 5.0
# Cannot divide by zero


# Q12. ATM withdrawal
class InsufficientBalanceError(Exception):
    pass

balance = 5000
amount = 6000

try:
    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")
    balance -= amount
    print("Balance:", balance)
except InsufficientBalanceError as e:
    print(e)
# Output: Insufficient balance


# Q13. Nested try-except
try:
    num = int("10")
    try:
        print(num / 0)
    except ZeroDivisionError:
        print("Inner exception handled")
except ValueError:
    print("Outer exception handled")
# Output: Inner exception handled


# Q14. Exception propagation
def display():
    return 10 / 0

try:
    display()
except ZeroDivisionError:
    print("Exception handled in main")
# Output: Exception handled in main


# Q15. Calculator with exception handling
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    operator = input("Enter operator (+,-,*,/): ")

    if operator == "+":
        print(a + b)
    elif operator == "-":
        print(a - b)
    elif operator == "*":
        print(a * b)
    elif operator == "/":
        print(a / b)
    else:
        raise ValueError("Invalid operator")

except ValueError as e:
    print("Error:", e)
except ZeroDivisionError:
    print("Cannot divide by zero")
# Input: 10, 2, +
# Output: 12

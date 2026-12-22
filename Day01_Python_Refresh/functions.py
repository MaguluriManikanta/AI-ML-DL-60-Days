# DAY 01 - PYTHON FUNCTIONS

print("PYTHON FUNCTIONS")


# 1. SIMPLE FUNCTION

def greet():
    print("Welcome to AI/ML Learning!")


greet()


# 2. FUNCTION WITH PARAMETERS

def add(a, b):
    result = a + b
    return result


answer = add(10, 20)
print("\nAddition:", answer)


# 3. SUBTRACTION

def subtract(a, b):
    return a - b


print("Subtraction:", subtract(20, 10))


# 4. MULTIPLICATION

def multiply(a, b):
    return a * b


print("Multiplication:", multiply(5, 4))


# 5. DIVISION

def divide(a, b):

    if b == 0:
        return "Cannot divide by zero"

    return a / b


print("Division:", divide(20, 5))


# 6. CALCULATE AVERAGE

def calculate_average(numbers):

    total = 0

    for num in numbers:
        total += num

    return total / len(numbers)


marks = [85, 90, 76, 95, 88]

print("\nAverage:", calculate_average(marks))


# 7. CHECK PASS OR FAIL

def check_result(marks):

    if marks >= 35:
        return "Pass"

    return "Fail"


print("\nResult:", check_result(80))
print("Result:", check_result(20))


# 8. CHECK PRIME NUMBER

def is_prime(number):

    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):

        if number % i == 0:
            return False

    return True


print("\nPrime:", is_prime(17))
print("Prime:", is_prime(20))


# 9. FIND LARGEST NUMBER WITHOUT MAX()

def find_largest(numbers):

    largest = numbers[0]

    for num in numbers:

        if num > largest:
            largest = num

    return largest


numbers = [10, 50, 30, 90, 20]

print("\nLargest:", find_largest(numbers))


# 10. FACTORIAL FUNCTION

def factorial(number):

    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


print("\nFactorial:", factorial(5))


# 11. LAMBDA FUNCTION

square = lambda x: x * x

print("\nSquare:", square(5))


# 12. CELSIUS TO FAHRENHEIT

def celsius_to_fahrenheit(celsius):

    return (celsius * 9/5) + 32


print("\nTemperature:", celsius_to_fahrenheit(30))
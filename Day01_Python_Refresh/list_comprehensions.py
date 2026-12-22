# DAY 01 - LIST COMPREHENSIONS

print("PYTHON LIST COMPREHENSIONS")


# 1. NORMAL LIST CREATION

numbers = []

for i in range(1, 11):
    numbers.append(i)

print("\nNormal List:", numbers)


# 2. LIST COMPREHENSION

numbers = [i for i in range(1, 11)]

print("List Comprehension:", numbers)


# 3. SQUARES OF NUMBERS

squares = [i * i for i in range(1, 11)]

print("\nSquares:", squares)


# 4. EVEN NUMBERS

even_numbers = [i for i in range(1, 21) if i % 2 == 0]

print("\nEven Numbers:", even_numbers)


# 5. ODD NUMBERS

odd_numbers = [i for i in range(1, 21) if i % 2 != 0]

print("\nOdd Numbers:", odd_numbers)


# 6. SQUARES OF ODD NUMBERS BETWEEN 1 AND 50

odd_squares = [i * i for i in range(1, 51) if i % 2 != 0]

print("\nOdd Squares:", odd_squares)


# 7. FILTER STUDENT MARKS

marks = [45, 23, 67, 89, 12, 90, 56]

passed = [m for m in marks if m >= 35]

print("\nPassed Students:", passed)


# 8. STUDENTS SCORING ABOVE 75

high_scores = [m for m in marks if m > 75]

print("\nHigh Scores:", high_scores)


# 9. CONVERT NUMBERS INTO SQUARES

numbers = [1, 2, 3, 4, 5]

result = [x ** 2 for x in numbers]

print("\nSquared Numbers:", result)


# 10. USING FUNCTIONS IN LIST COMPREHENSION

def square(x):
    return x * x


numbers = [1, 2, 3, 4, 5]

result = [square(x) for x in numbers]

print("\nFunction Result:", result)


# 11. CONVERT CELSIUS TO FAHRENHEIT

temperatures = [32, 35, 29, 40, 38, 27, 31, 42]

fahrenheit = [(c * 9/5) + 32 for c in temperatures]

print("\nFahrenheit:", fahrenheit)


# 12. FILTER TEMPERATURES ABOVE 35

high_temperatures = [t for t in temperatures if t > 35]

print("\nHigh Temperatures:", high_temperatures)


# 13. REMOVE DUPLICATES

numbers = [1, 2, 3, 2, 4, 3, 5]

unique_numbers = list(dict.fromkeys(numbers))

print("\nUnique Numbers:", unique_numbers)
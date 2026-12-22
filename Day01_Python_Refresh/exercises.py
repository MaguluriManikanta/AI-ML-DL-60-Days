# DAY 01 - PYTHON PRACTICAL EXERCISES

print("DAY 01 PYTHON EXERCISES")


# EXERCISE 1: PRINT NUMBERS FROM 1 TO 100

print("\nExercise 1")

for i in range(1, 101):
    print(i, end=" ")

print()


# EXERCISE 2: EVEN NUMBERS BETWEEN 1 AND 50

print("\nExercise 2")

for i in range(1, 51):

    if i % 2 == 0:
        print(i, end=" ")

print()


# EXERCISE 3: SUM OF NUMBERS

print("\nExercise 3")

total = 0

for i in range(1, 101):
    total += i

print("Total:", total)


# EXERCISE 4: FACTORIAL

print("\nExercise 4")

number = 5
result = 1

for i in range(1, number + 1):
    result *= i

print("Factorial:", result)


# EXERCISE 5: PRIME NUMBER CHECK

print("\nExercise 5")

number = 17

if number < 2:
    print("Not Prime")

else:

    is_prime = True

    for i in range(2, int(number ** 0.5) + 1):

        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print("Prime Number")

    else:
        print("Not Prime")


# EXERCISE 6: FIND LARGEST NUMBER WITHOUT MAX()

print("\nExercise 6")

numbers = [10, 50, 30, 90, 20]

largest = numbers[0]

for num in numbers:

    if num > largest:
        largest = num

print("Largest Number:", largest)


# EXERCISE 7: CALCULATE AVERAGE

print("\nExercise 7")

numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total += num

average = total / len(numbers)

print("Average:", average)


# EXERCISE 8: ODD NUMBER SQUARES

print("\nExercise 8")

odd_squares = [i * i for i in range(1, 51) if i % 2 != 0]

print(odd_squares)


# EXERCISE 9: STUDENT DATASET PROCESSING

print("\nExercise 9")

marks = [45, 89, 32, 67, 90, 23, 78, 56, 91, 34]

average = sum(marks) / len(marks)

highest = max(marks)

lowest = min(marks)

passed = [m for m in marks if m >= 35]

above_75 = [m for m in marks if m > 75]

print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Passed:", passed)
print("Above 75:", above_75)
print("Number of Passed Students:", len(passed))


# EXERCISE 10: TEMPERATURE DATASET PROCESSING

print("\nExercise 10")

temperatures = [32, 35, 29, 40, 38, 27, 31, 42]

average = sum(temperatures) / len(temperatures)

above_average = [t for t in temperatures if t > average]

fahrenheit = [(t * 9/5) + 32 for t in temperatures]

print("Average Temperature:", average)

print("Above Average Temperatures:", above_average)

print("Fahrenheit Temperatures:", fahrenheit)
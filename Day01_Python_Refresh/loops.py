# DAY 01 - PYTHON LOOPS

print("Welcome to my 60-Day AI/ML/DL Journey!")

# 1. FOR LOOP
print("\n1. FOR LOOP")

for i in range(1, 11):
    print(i)


# 2. PRINT EVEN NUMBERS
print("\n2. EVEN NUMBERS")

for i in range(1, 51):
    if i % 2 == 0:
        print(i)


# 3. SUM OF NUMBERS FROM 1 TO 100
print("\n3. SUM OF NUMBERS")

total = 0

for i in range(1, 101):
    total += i

print("Sum:", total)


# 4. WHILE LOOP
print("\n4. WHILE LOOP")

i = 1

while i <= 10:
    print(i)
    i += 1


# 5. BREAK STATEMENT
print("\n5. BREAK STATEMENT")

for i in range(1, 11):
    if i == 6:
        break
    print(i)


# 6. CONTINUE STATEMENT
print("\n6. CONTINUE STATEMENT")

for i in range(1, 11):
    if i == 5:
        continue
    print(i)


# 7. NESTED LOOPS
print("\n7. NESTED LOOPS")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# 8. MULTIPLICATION TABLE
print("\n8. MULTIPLICATION TABLE")

number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 9. FACTORIAL
print("\n9. FACTORIAL")

number = 5
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial:", factorial)


# 10. PRIME NUMBERS BETWEEN 1 AND 100
print("\n10. PRIME NUMBERS")

for number in range(2, 101):

    is_prime = True

    for i in range(2, int(number ** 0.5) + 1):

        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(number, end=" ")

print()
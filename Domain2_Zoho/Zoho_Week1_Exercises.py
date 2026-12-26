# Exercise 1: Check positive, negative or zero
num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# Exercise 2: Check even or odd
num = int(input("\nEnter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# Exercise 3: Find the largest of three numbers
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Largest number:", max(a, b, c))


# Exercise 4: Print numbers from 1 to 10
print("\nNumbers from 1 to 10:")

for i in range(1, 11):
    print(i)


# Exercise 5: Calculate sum of first N natural numbers
n = int(input("\nEnter N: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)
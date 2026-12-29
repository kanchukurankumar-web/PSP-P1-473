# Program to find sum of N natural numbers

n = int(input("Enter N value: "))
total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum of first", n, "natural numbers =", total)
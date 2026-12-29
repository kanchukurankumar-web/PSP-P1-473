# Program to Trace / Dry-Run - Sum of N Natural Numbers

n = int(input("Enter N value: "))
total = 0

print("Step | i | total (before) | total (after)")
print("-----------------------------------------")

for i in range(1, n + 1):
    before = total
    total = total + i
    print(f"{i}    | {i} | {before}          | {total}")

print("-----------------------------------------")
print("Final Sum =", total)
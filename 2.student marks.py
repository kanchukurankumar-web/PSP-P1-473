# Program to classify student's grade based on marks

marks = float(input("Enter student's marks: "))

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
elif marks >= 0:
    grade = "Fail"
else:
    grade = "Invalid Marks"

print("Marks =", marks)
print("Grade =", grade)
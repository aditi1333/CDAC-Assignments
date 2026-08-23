print("Enter subject-wise score to calculate the grade")

n1 = int(input("Maths: "))
n2 = int(input("Science: "))
n3 = int(input("History: "))
n4 = int(input("Geography: "))
n5 = int(input("English: "))

total = n1 + n2 + n3 + n4 + n5

print("Total =", total)

if total >= 90:
    print("Grade: EX")
elif total >= 80:
    print("Grade: A")
elif total >= 70:
    print("Grade: B")
elif total >= 60:
    print("Grade: C")
else:
    print("Grade: F")
names = []

n = int(input("How many students? "))

for i in range(n):
    name = input("Enter student name: ")
    names.append(name)

names.sort()

print("\nSorted Names:")
for name in names:
    print(name)
strings = ["apple", "banana", "apple", "mango", "banana", "orange", "apple"]

duplicates = []

for i in range(len(strings)):
    if strings.count(strings[i]) > 1 and strings[i] not in duplicates:
        duplicates.append(strings[i])

print("Duplicate Strings:")

for string in duplicates:
    print(string)
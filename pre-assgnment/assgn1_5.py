print("number of uppercase/lowercase/digits/other chategory")
str1= input("Enter any string: ")
upper_count,lower_count,digit_count,other_count =0,0,0,0

for i in range(len(str1)):
    char = str1[i]

    if char.isupper():
        upper_count+=1
    elif char.islower():
        lower_count+=1
    elif char.isdigit():
        digit_count+=1
    else:
        other_count+=1

print(f"Uppercase charectors: {upper_count}")
print(f"Lowercase charectors: {lower_count}")
print(f"Digit charectors: {digit_count}")
print(f"Other charectors: {other_count}")

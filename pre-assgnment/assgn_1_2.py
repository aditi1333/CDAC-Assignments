def find_fact(n):
    if n<0: 
        print("factorial is not for negative number")
    elif n==1 or n==0:
        return 1
    fact =1
    for i in range (2,n+1):
        fact *= i
    return fact

f = int(input("write the number to get the factorial\n"))
print(find_fact(f))

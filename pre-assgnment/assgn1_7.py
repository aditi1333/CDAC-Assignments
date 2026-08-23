def table(a,b):
    for i in range(a,b+1):
        for j in range(1,11):
            print(i*j)

print("tables from n to m")
n = int(input("n "))
m=int(input("m "))
table(n,m)
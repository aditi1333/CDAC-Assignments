def fibbonaci(n):
    a=0
    b=1
    series=[]
    for i in range(n):
        series.append(a)        
        a,b = b, a+b
    return series

print("fibbonaci series")
n=int(input("how many numbers you want?\n"))
print(fibbonaci(n))

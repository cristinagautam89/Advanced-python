a=int(input("enter first number"))
print(a)
b=int(input("enter second number"))
print(b)
c=int(input("enter third number"))
print(c)
if a>b and b>c:
    print("A is greatest")
elif b>a and b>c:
    print("B is greatest")
else:
    print("C is greatest")
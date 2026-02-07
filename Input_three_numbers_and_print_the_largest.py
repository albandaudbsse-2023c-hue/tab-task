a = int(input("enter any number: "))
b = int(input("enter any number: "))
c = int(input("enter any number: "))
if (a>b and a>c):
    print("A is greater than B and C" , a)
elif (b>c and b>c):
    print("B is greater than A and C" , b)
elif (c>b and c>a):
    print("C is greater than B and A" , c)
else:
    print("all are equal")
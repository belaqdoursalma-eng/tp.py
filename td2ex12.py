import math
a=float(input("entrer a:"))
b=float(input("entrer b:"))
c=float(input("entrer c:"))
if a==0:
    if b!=0:
        x=-c/b
        print("x=",x)
    elif c==0:
        print("infinite solutions")
    else:
        print("pas de solution")
else:
    delta=b**2-4*b*c
    print("delta=",delta)
    if delta>0:
        x1=(-b+math.sqrt(delta))/(2*a)
        x2=(-b-math.sqrt(delta))/(2*a)
        print("x1=",x1)
        print("x2=",x2)
    elif delta ==0:
        x=-b/(2*a)
        print("x=",x)
    else:
        print("pas de solutions dans R")
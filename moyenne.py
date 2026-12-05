n1=float(input("saisir n1:"))
n2=float(input("saisir n2:"))
n3=float(input("saisir n3:"))
m=(n1+n2+n3)/3
print("la moyenne est:",m)
if m<10:
    print("insuffisant")
elif m>=12 and m<14 :
    print("assez bien")
elif m>=14 and m<16 :
    print("bien")
else :
    print("tres bien")
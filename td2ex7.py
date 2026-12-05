N1=input("nom de personne 1:")
A1=int(input("age de personne 1:"))
N2=input("nom de personne 2:")
A2=int(input("age de personne 2 :"))
N3=input("nom de personne 3:")
A3=int(input("age de personne 2:"))
if A1>A2 and A1>A3:
    print(N1)
elif A2>A1 and A2>A3:
    print(N2)
else :
    print(N3)
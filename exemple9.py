N=int(input("donner un nombre entre 10 et 20 :"))
while N<10 or N>20:
    if N<10 :
        print("plus petit")
    else: 
        print("plus grand")
    N=int(input("donner un nombre entre 10 et 20 :"))
    print("bravo")
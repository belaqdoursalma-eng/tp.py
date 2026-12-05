Q=int(input("la quantite achetee est:"))
Prix=int(input("le prix est:"))
T=Q*Prix
R=T*0.25
pf=T-R
print("prix avant reduction:",T)
print("montant de la reduction est :",R)
print("prix final payer:", pf)
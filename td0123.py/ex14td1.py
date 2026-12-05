Montant=int(input("saisir le montant en dirhams marocains (MAD):"))
taux=int(input("saisir le taux de conversion MAD en EUR:"))
Montanteur = Montant/taux
print(f"le montant en EUR est:{Montanteur:.2f}","EUR")
A=int(input("saisir A:"))
B=int(input("saisir B:"))
if A<B:
    A=B
B=int(input("donner c :"))
if B>A:
    A=B
B=int(input("donner D:"))
if B>A:
    A=B
print("le maximum est:",A)
       
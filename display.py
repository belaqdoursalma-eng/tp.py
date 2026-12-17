from management import existe 
from data import*
#recherche et afficher un livre 
def search_book(isbn):
    global books
    p=existe(isbn)
    if p>=0:
        print("isbn:",books[p]["isbn"])
        print("title:",books[p]["title"])
        print("Author:",books[p]["Author"])
        print("copies:",books[p]["copies"])
    else:
        print("livre n'existe pas dans la liste")

#afficher le livre avec le maximum de copies 
def display_max_copies():
    global books
    if len(books)==0:
        print("la liste est vide")
    else:
        p=0
        for i in range(len(books)):
            if books[i]["copies"]>books[p]["copies"]:
                p=i
        print("isbn:",books[p]["isbn"])
        print("title:",books[p]["title"])
        print("Author:",books[p]["Author"])
        print("copies:",books[p]["copies"])

# afficher tous les livres 
def display_books():
    global books
    if len(books)==0:
        print("la liste est vide ")
    else:
        for i in range(len(books)):
            print("isbn:",books[i]["isbn"])
            print("title:",books[i]["title"])
            print("Author:",books[i]["Author"])
            print("copies:",books[i]["copies"])
print("--------------------------------")

# afficher l'auteur ayant le plus grand nombre de livres 
def display_top_author():
    global books
    if len(books)==0:
        print("la liste est vide")
    else:
        Authors={}
        for i in range(len(books)):
            author=books[i]["Author"]
            if author in Authors :
                Authors[author]+=1
            else:
                Authors[author]=1
        m=max(Authors.values())
        for author in Authors :
            if Authors[author]==m:
                print("Authors:",author)
                print("Number of books:",m)
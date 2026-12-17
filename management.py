from data import*
#recherche l'existence d'un livre 
def existe(isbn):
    global books

    for i in range(len(books)):
        if books[i]["isbn"]==isbn:
            return i
    return -1

#ajouter un livre 
def add_book(LV):
    global books
    p=existe(LV["isbn"])
    if p>=0:
        print("impossible d'ajouter un livre deja existe")
    elif LV["copies"]>0:
        books.append(LV)
        print("livre ajoutee")
    else:
        print("le nombre d'exemplaires est negatif. impossible d'ajouter ce livre") 

# supprimer un livre 
def delete_book(isbn):
    global books
    p=existe(isbn)
    if p>=0:
        del books[p]
        print("livre supprime ")
    else:
        print("livre n'existe pas dans la liste ")

# modifier le nombre d'exemplaires 
def update_copies(isbn,quantity):
    global books
    p=existe(isbn)
    if p>=0:
        if books[p]["copies"]+quantity>=0:
            books[p]["copies"]+=quantity
            print("modification effectuee")
        else:
            print("nombre d'exemplaires invalide ")
    else:
        print("livre n'existe pas dans la liste ")
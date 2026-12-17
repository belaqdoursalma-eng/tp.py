from management import add_book, Delete_book, Update_copies
from display import search_book, display_max_copies, display_books, display_top_author

def display_menu():
    print("========== LIBRARY MANAGEMENT MENU ========== ")
    print("\t1. Add a new book")
    print("\t2. Delete a book")
    print("\t3. Search and display a book")
    print("\t4. Display the book with maximum copies")
    print("\t5. Update the book copies")
    print("\t6. Display aall books")
    print("\t6. Display the author with the highest number of books")
    print("\t8. Exit")
    print("===============================================================")
    ch=int(input("entrer your choise :"))
    return ch
def main():
    while True:
        ch=display_menu()
        match ch:
            case 1:
                LV={}
                LV=["isbm"]=input("enter isbn:")
                LV["title"]=input("enter title:")
                LV["Author"]=input("enter Author:")
                LV["copies"]=int(input("enter copies:"))
                add_book(LV)
            case 2:
                isbn=input("enter isbn:")
                search_book(isbn)
            case 3:
                isbn=input("enter isbn:")
                search_book(isbn)
            case 4:
                display_max_copies()
            case 5:
                isbn=input("enter isbn:")
                quantity=int(input("enter quantity:"))
                Update_copies(isbn,quantity)
            case 6:
                display_books()
            case 7:
                display_top_author()
            case 8:
                print("Goodbye!")
                break
            case _:
                print("invalide choice!")
main()
                   
                

from data import *

def existe(s):
    global Books
    for i in Books:
        if i["ISBN"]==s:
            return True

    return False


def add_book(LV):
    global Books
    ts=existe(LV["ISBN"])
    if ts == True:
        print("Impossible d'ajouter un livre deja existe ")
    elif LV["copies"]>0:
        Books.append(LV)
        print("Livre ajoute")
    else:
        print("Le nombre d'exemplaires est negatif. Impossible d'ajouter ce livre")


def delete_book(s):
    global Books
    ts=existe(s)
    if ts :
        for i in range(len(Books)):
            if Books[i]["ISBN"]==s:
                Books.pop(i)
                print(" Livre supprime ")
                break
    else:
        print(" Livre n'existe pas dans la liste")


def update_copies(isbn, quantity):
    global Books
    ts=existe(isbn)
    if ts == True:
        for i in range(len(Books)):
            if Books[i]["ISBN"]==isbn:
                nb=Books[i]["copies"]+quantity
                if nb>=0:
                    Books[i]["copies"]=nb
                    print("Nombre d'exemplaires modifie :", nb)
                else:
                    print("Quantite invalide. Le nombre d'exemplaires ne peut pas etre negatif")
                break
    else:
        print(" Livre n'existe pas dans la liste")
from data import Books


def search_book(isbn):
    global Books
    trouve=False
    for i in Books:
        if i["ISBN"]==isbn:
            print("ISBN :", i["ISBN"])
            print("Titre :", i["title"])
            print("Auteur :", i["author"])
            print("Exemplaires :", i["copies"])
            trouve=True
    if trouve==False:
        print(" Livre n'existe pas dans la liste")


def display_max_copies():
    global Books
    if len(Books)==0:
        print("La liste est vide")
    else:
        m=Books[0]
        for i in Books:
            if i["copies"]>m["copies"]:
                m=i
        print("Livre avec le maximum d'exemplaires :")
        print("Titre :", m["title"])
        print("Auteur :", m["author"])
        print("Exemplaires :", m["copies"])


def display_books():
    global Books
    if len(Books)==0:
        print("La liste est vide")
    else:
        for i in Books:
            print("ISBN :", i["ISBN"])
            print("Titre :", i["title"])
            print("Auteur :", i["author"])
            print("Exemplaires :", i["copies"])
            print("-------------------")


def compter(v, L):
    c=0
    for n in L:
        if n==v:
            c+=1
    return c


def display_top_author():
    global Books
    if len(Books)==0:
        print("La liste est vide")
    else:
        auteurs=[]
        for i in Books:
            auteurs.append(i["author"])

        S=set(auteurs)
        D={}
        for k in S:
            X=compter(k, auteurs)
            D[k]=X

        m=max(D.values())
        print("Auteur(s) avec le plus grand nombre de livres :")
        for k in D:
            if D[k]==m:
                print(k, ":", m, "livre(s)")
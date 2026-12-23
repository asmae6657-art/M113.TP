n = int(input("Entrez un entier positif : "))
ch = str(n)
nbrs = len(ch)
somme = 0
for c in ch:
    somme += int(c) ** nbrs
if somme == n:
    print(n, "est un nombre d'Armstrong.")
else:
    print(n, "n'est pas un nombre d'Armstrong.")
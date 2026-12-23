chaine = input("Entrez une chaîne à compresser : ")
resultat = ""
i = 0
n = len(chaine)
while i < n:
    caractere_actuel = chaine[i]
    compteur = 0
    while i < n and chaine[i] == caractere_actuel:
        compteur += 1
        i += 1
    resultat += caractere_actuel + str(compteur)
print("Résultat :", resultat)
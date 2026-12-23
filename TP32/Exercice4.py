ch= input("Entrez la chaîne principale : ")
motif = input("Entrez le motif à rechercher : ")
n = len(ch)
m = len(motif)
trouve = False
position = -1
for i in range(n - m + 1):
    correspond = True 
    for j in range(m):
        if ch[i + j] != motif[j]:
            correspond = False
            break 
    if correspond:
        trouve = True
        position = i
        break 
if trouve:
    print("Le motif '" + motif + "' est trouvé à l'indice", position)
else:
    print("Le motif '" + motif + "' n'est pas présent dans la chaîne.")
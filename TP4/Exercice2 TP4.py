equipements ={"ECG001": "Fonctionnel", "IRM001": "En maintenance", "SCN001": "Fonctionnel", "ECH001": "Hors service"}
print(equipements)
print(equipements["IRM001"])
equipements["DEF001"]="Fonctionnel"
equipements["ECH001"]="En maintenance"
equipements.pop("SCN001")
print("Fonctionnels :")
for k, v in equipements.items():
    if v == "Fonctionnel":
        print(k)
print("Total :", len(equipements))
nb_fonc = 0
for v in equipements.values():
    if v == "Fonctionnel":
        nb_fonc = nb_fonc + 1
print("Nombre fonctionnels :", nb_fonc)
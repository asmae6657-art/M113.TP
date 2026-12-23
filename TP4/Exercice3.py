equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print(equip)
equip.append("Défibrillateur")
equip.remove("Scanner")
print(equip)
if "ECG" in equip:
    print("ECG existe")
print("Plus de 8 caracteres :")
for i in equip:
    if len(i) > 8:
        print(i)
print("Nombre total :", len(equip))
copie = equip.copy()
print("Liste 1 :", equip)
print("Liste 2 :", copie)
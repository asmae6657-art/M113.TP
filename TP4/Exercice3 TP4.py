constantes = {"temperature": 37.2, "frequence cardiaque": 78, "frequence respiratoire": 16, "saturation oxygene": 98}
print(constantes)
print(constantes["temperature"])
constantes["frequence cardiaque"] = 82
moy = sum(v for v in constantes.values() 
if isinstance(v, (int, float))) / sum (1 for v in constantes.values() if isinstance(v, (int, float)))
for cle, val in constantes.items():
    print(cle, ":", val)
moy = sum(constantes.values()) / len(constantes)
print("Moyenne valeurs :", moy)
print("Noms :", list(constantes.keys()))
A = int(input("Nombre de A : "))
T = int(input("Nombre de T : "))
G = int(input("Nombre de G : "))
C = int(input("Nombre de C : "))
total = A + T + G + C
p = (G + C) / total * 100
print(f"Le pourcentage de GC est : {p:.2f} %")
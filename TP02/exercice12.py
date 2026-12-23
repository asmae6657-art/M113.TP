a = float(input("Entrez la valeur de a : "))
b = float(input("Entrez la valeur de b : "))
c = float(input("Entrez la valeur de c : "))

# Cas où a = 0 (l'équation devient du premier degré : bx + c = 0)
if a == 0:
    if b == 0:
        if c == 0:
            print("L'équation admet une infinité de solutions (tout réel est solution).")
        else:
            print("L'équation n'admet aucune solution dans R.")
    else:
        x = -c / b
        print("C'est une équation du premier degré. Solution unique : x =", x)

# Cas où a != 0 (équation du second degré)
else:
    delta = b**2 - 4 * a * c
    print("Le discriminant delta vaut :", delta)

    if delta > 0:
        x1 = (-b - delta**0.5) / (2 * a)
        x2 = (-b + delta**0.5) / (2 * a)
        print("Deux solutions réelles distinctes :")
        print("x1 =", x1)
        print("x2 =", x2)
        
    elif delta == 0:
        x0 = -b / (2 * a)
        print("Une solution réelle double : x0 =", x0)
        
    else:
        print("Le discriminant est négatif : aucune solution réelle dans R.")
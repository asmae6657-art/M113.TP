quantite = int(input("Taper quantite : "))
prix = float(input("Taper prix unitaire : "))
total = quantite * prix
reduction = total * 0.15
final = total - reduction
print("Total avant reduction =", total)
print("Reduction =", reduction)
print("Prix final =", final)
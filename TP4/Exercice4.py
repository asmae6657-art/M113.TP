A = [36.8, 37.2, 37.0, 36.9]
B = [37.1, 38.0, 37.5, 37.3]
fusion=A +B
print("Fusion :",fusion)
print("Moyenne :", sum(fusion) / len(fusion))
print("Max :", max(fusion))
print("Min :", min(fusion))
for i in fusion:
    if i > 37.5:
        print(i)
print("Tri croissant :", sorted(fusion))
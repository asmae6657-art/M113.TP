a1 = (72, 75, 78, 80)
a2 = (74, 76, 79, 82)
if a1==a2:
    print("Ils sont identiques")
elif a1>a2:
    print("a1 est plus grand que a2")
else:
    print("a2 est plus grand que a1")
print(a1)
print(a2)
B1=sum(a1)/len(a1)
print("La moyenne de a1 est",B1)
B2=sum(a2)/len(a2)
print("La moyenne de a2 est",B2)
if B1>B2:
    print(" La moyenne de A est plus grande")
else:
    print("La moyenne de B est plus grande")
fr = [72, 75, 80, 78, 85, 90, 76, 82] 
print(fr)
fr.append(77)
print(fr)
fr.sort()
print(fr)
fr.sort(reverse=True)
print(fr)
print(fr.index(80))
if fr==90:
 print("90 existe")
else:
 print("90 n existe pas")
L=[]
for i in fr:
    if i>80:
        L.append(i)
print(L)        
print("La moyenne est",sum(L)/len(L)) 
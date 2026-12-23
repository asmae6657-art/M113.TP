temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4] 
print(temperatures)
print(temperatures[0])
print(temperatures[-1])
print(temperatures[2])
temperatures.append(37.2)
print(temperatures)
temperatures[1]=37
temperatures.remove(38.2)
print(temperatures)
print(len(temperatures))
print("La moyenne est",sum(temperatures)/len(temperatures))
print("Le max",max(temperatures)," Le min", min(temperatures))
for i in temperatures:
    if i>37.5:
        print(i)

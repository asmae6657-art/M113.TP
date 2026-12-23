A = {"P001", "P002", "P003", "P004", "P005"}
B = {"P003", "P004", "P006", "P007"} 
print("Les patients de A :", A)
print("Les patients de B :", B)
print("Les patients dans les deux services:",A.intersection(B))
print("Les patients dans service A sont:",A.difference(B))
print("Les patients dans le service B sont:",B.difference(A))
set=set(A.union(B))
for i in set:
    print(i)
print(len(set))

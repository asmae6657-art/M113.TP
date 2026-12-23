GA = {"Python", "C", "SQL", "Git"}
GB = {"Python", "Java", "SQL", "Linux"} 
print("Les competences communes sont:",GA.intersection(GB))
print(GA)
print(GB)
SET=GA.union(GB)
print(SET)
if GA==GB:
    print("Les deux sont égaux")
else:
    print("Les deux sont différents")
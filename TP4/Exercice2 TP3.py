ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"] 
SET=set(ID)
print(SET)
for i in SET:
    print(i)
print(len(SET))
if ID==SET:
    print("Les deux sont égaux")
elif len(ID)>len(SET):
    print("ID est plus grand que SET")  
else:
    print("SET est plus grand que ID")
for i in SET:
    if ID.count(i) and ID.count(i)>1:
        print("le nombre de",i ,"est",ID.count(i))

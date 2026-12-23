N=int(input("Taper un nombre:")) 
for i in range(1,N+1):
    for j in range(1,N+1):
        print(i*j,end="\t")
    print( )       
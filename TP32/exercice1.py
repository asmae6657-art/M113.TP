N=int(input("Saisir un nombre:"))
S=0
for i in range (1,N+1):
    N%i==0
    S=S+i
if S==N:
    print("C est un nombre parfait.")
else:
    print("Ce n est pas un nombre parfait.")
A = int(input("Entrez N : "))
for J in range(1, A+ 1):
    so=0
    for i in range(1, J):
        if J % i == 0:
            so=so+i
    if so==J:
        print(J)


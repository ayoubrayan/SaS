def nombre_premier(N):
    if N <= 1:
        return False
    compteur = 0
    for i in range(1, N+1):
        if(N % i == 0):
            compteur += 1
    return compteur == 2

def compter_premiers(N):
    compteur = 0
    for i in range(2, N+1):
        if nombre_premier(i):
            compteur += 1
    return compteur
print(nombre_premier(97))

# print(compter_premiers(100))
# a vaut None parce que la fonction double_affiche ne contient pas return.

def double(x):
    return x * 2

assert double(0) == 0
assert double(4) == 5
assert double(-1) == -2
print("everything is fine")

def mention(note):
    if note < 0 or note > 20:
        return "Note invalide"
    elif note < 10:
        return "Ajourné"
    elif note < 12:
        return "Passable"
    elif note < 14:
        return "Assez bien"
    elif note < 16:
        return "Bien"
    else:
        return "Très bien"
    
resultat = mention(15)
print("Résultat :", resultat)
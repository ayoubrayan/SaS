h = int(input("Hauteur: "))
j = h - 1
for i in range(1, h + 1):
    print(" " * j + "*" * (2 * i - 1) + " " * j)
    j -= 1
start = int(input("Start: "))
compteur = 0
max =   0
while start != 1:
    if(start % 2 == 0):
        start = start // 2
        compteur += 1
    else:
        start = (start * 3) + 1
        compteur += 1
    if start >= max:
        max = start
print("Steps: ", compteur)
print("Max: ", max)

        
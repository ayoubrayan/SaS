number = int(input("Number: "))
if(number % 2 == 0):
    print("even")
else:
    print("odd")

age = 17
# age = 18
# age = 19
if age >= 18:
    print("major")
else:
    print("miner")

note = 16
if note >= 10:
    print("bien")
elif note >= 14:
    print("passable")
else:
    print("not allowed")

note = 13
# note = -13
if(note >= 0 and note <= 20):
    print("Valid")
elif(note < 0 or note > 20):
    print("Non valid")
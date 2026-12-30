import random

secret = random.randint(1, 100)
choice = 0
tries = 0
while choice != secret and tries < 7:
    choice = int(input("Number: "))
    tries += 1
    if choice < secret:
        print("plus petit")
    elif choice > secret:
        print("plus grand")
    else:
        print(f"You got it in {tries} tries!")
if choice != secret:
    print(f"Game over! The number was {secret}.")
article = input("Article : ")
prix = float(input("Prix : "))
quantity = int(input("Quantité :"))
remise_per = float(input("Remise en % :"))
total = prix * quantity
remise = (total * remise_per) / 100
payer = total - remise
print(f"Total : {total:.2f} DH")
print(f"Remise : {remise:.2f} DH")
print(f"À payer : {payer:.2F} DH")
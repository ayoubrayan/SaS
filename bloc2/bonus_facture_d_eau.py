volume = float(input("Volume in m³:"))
if(volume < 0):
    print("Error")
elif volume <= 6:
    pay = volume * 2
    print(f"Payment due: {pay:.2f} DH")
elif volume <= 20:
    pay = (6 * 2) + (volume - 6) * 5
    print(f"Payment due: {pay:.2f} DH")
else:
    pay = (6 * 2) + (14 * 5) + (volume - 20) * 8
    print(f"Payment due: {pay:.2f} DH")
change = int(input("Change due: "))
bills_50 = change // 50
rest = change % 50
bills_20 = rest // 20
rest = rest % 20
bills_10 = rest // 10
rest = rest % 10
coins_5 = rest // 5
rest = rest % 5
coins_2 = rest // 2
rest = rest % 2
coins_1 = rest
print("50s:", bills_50)
print("20s:", bills_20)
print("10s:", bills_10)
print("5s:", coins_5)
print("2s:", coins_2)
print("1s:", coins_1)

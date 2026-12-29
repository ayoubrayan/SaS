meter = int(input("Meter price: "))
time_input = input("Time (0 to 23): ")
if time_input == "" or meter < 0 or int(time_input) < 0 or int(time_input) > 23:
    print("Error")
else:
    time = int(time_input)
    if(6 <= time < 20):
        pay = meter
    elif(time >= 20 or time < 6):
        pay = meter * 1.5
    print(f"Payment due: {pay:.2f} DH")
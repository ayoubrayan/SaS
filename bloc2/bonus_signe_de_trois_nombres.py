n = int(input("First number:"))
m = int(input("Second number:"))
l = int(input("Third number:"))
if(n == 0 or m == 0 or l == 0):
    print("Zero")
elif(n > 0 and m > 0 and l > 0) or (n < 0 and m < 0 and l > 0) or (n < 0 and m > 0 and l < 0) or (n < 0 and m > 0 and l < 0) or (n > 0 and m < 0 and l < 0):
    print("Positive")
else:
    print("Negative")
total = 0
for n in range(1, 4):
    total = total + n
    print("round", n, "total", total)
# n => 1, 2, 3
# total => 1, 3, 6

n = 1
while n <= 3:
    n = n + 1 #without n = n + 1 infinite loop()
print("n at output:", n)

for n in range(1, 8):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)

while True:
    word = input("Type a word: ")
    if word.lower().strip() == "stop":
        print("Program is finished")
        break
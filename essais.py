# 12 => integer
# "12" => string
# 12.5 => float
arr = [12, "12", 12.5]
for i in arr:
    print(type(i))

n = input("Enter a number:")
print(n * 2)

n = int(input("Enter a number:"))
print(n * 2)

a = 1
b = 2
a, b = b, a
print(a, b)
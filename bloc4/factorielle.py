def factorielle(N):
    if N < 0:
        return None
    fact = 1
    for i in range(N, 1, -1):
        fact *= i
    return fact

print(factorielle(5))
def est_carre_parfait(N):
    return N >= 0 and (N ** 0.5) % 1 == 0

print(est_carre_parfait(16))
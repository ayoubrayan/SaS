duree = int(input("Durée en secondes : "))
hours = duree // 3600
rest = duree % 3600
mins = rest // 60
seconds = rest % 60
print(f"{hours} h {mins:02d} min {seconds:02d} s")
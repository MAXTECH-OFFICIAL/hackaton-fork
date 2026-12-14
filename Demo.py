from vanatoare_comori import low
from medium import medium
from High import high
print("Bine ai venit la vanatoarea de comori!")
print("Alege o dificultate: 1. usor, 2. mediu sau 3. greu")
while True:
    if input() == "1":
        low()
    elif input() == "2":
        medium()
    elif input() == "3":
        high()
    print("Vrei sa mai joci o data? Scrie da / nu: ")
    if input().lower() == "da":
        continue
    else:
        print("La revedere!")
        break
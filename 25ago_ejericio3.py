import random as rd

Vingreso = []
for i in range(20): # 20 valores entre 1 y 30
    Vingreso.append(rd.randint(1, 30))

print("Valores generados:")
print(Vingreso)

Valtos = []
Vmedios = []
Vbajos = []

for i in Vingreso:
    if i >= 25:
        Valtos.append(i)
    elif i >= 15:
        Vmedios.append(i)
    else:
        Vbajos.append(i)

print("\nAltos (>=25):")
print(Valtos)

print("\nMedios (>=15 y <25):")
print(Vmedios)

print("\nBajos (<15):")
print(Vbajos)
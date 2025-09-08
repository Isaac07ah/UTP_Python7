import random

# Generar lista de 10 números aleatorios del 1 al 100
numeros = [random.randint(1, 100) for _ in range(10)]
print("Lista original:", numeros)

# Ordenamiento burbuja ascendente
for i in range(len(numeros)-1):
    for j in range(len(numeros)-1-i):
        if numeros[j] > numeros[j+1]:
            numeros[j], numeros[j+1] = numeros[j+1], numeros[j]

print("Lista ordenada ascendente (burbuja):", numeros)

# Ordenamiento burbuja descendente
for i in range(len(numeros)-1):
    for j in range(len(numeros)-1-i):
        if numeros[j] < numeros[j+1]:
            numeros[j], numeros[j+1] = numeros[j+1], numeros[j]

print("Lista ordenada descendente (burbuja):", numeros)
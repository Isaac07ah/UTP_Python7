
import random as rd
lista=[] #lista vacia
for i in range (5): #incio de un bucle con el :
    num= rd.randint(1,10)
    lista.append(num) #el identado es el espaciado
print(lista)
vol_squrt=[]
V = [4.5, 2.32, 4.88]
for i in V:
    vol_squrt.append(i*i)
print(f"el voltaje al cuadrado es: {vol_squrt}")

lecturas = [4.95, 5.10, 4.88]
for idx, vol in enumerate(lecturas, start=1):
    print(f"{idx}: {vol:.2f} V")
import random as rd

lista=[] # Lista vacía

for i in range(10):
    num = rd.randint(1,10) # 10 valores aleatorios de 0 a 10
    lista.append(num)

print("Lista de voltajes generados:")
print([f"{v:.2f}" for v in lista])  # con 2 decimales

# 3. altos o bajos
for v in lista:
    if v > 5:
        print(f"{v:.2f} V → Voltaje alto")
    else:
        print(f"{v:.2f} V → Voltaje bajo")
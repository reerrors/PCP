import random
matriz = []

for i in range(3):
    col = []
    for j in range(4):
        col.append(0)
    matriz.append(col)

for i in range(3):
    for j in range(4):
        matriz[i][j] = random.randint(0, 1)

print(matriz)

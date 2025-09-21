import random


def gera_matriz():
    matriz = []
    for i in range(3):
        col = []
        for j in range(3):
            col.append(0)
        matriz.append(col)

    for i in range(3):
        for j in range(3):
            matriz[i][j] = random.randint(-9, 9)

    return matriz


def soma_matriz(matriz1, matriz2):
    matriz = []
    for i in range(3):
        col = []
        for j in range(3):
            col.append(matriz1[i][j]+matriz2[i][j])
        print(col)
        matriz.append(col)
    return matriz


matriz1 = gera_matriz()
matriz2 = gera_matriz()
matrizSoma = soma_matriz(matriz1, matriz2)

def cria_vetor_invertido(n):
    vetor = []
    vetorInvertido = []
    for i in range(n):
        vetor.append("0")

    word = input("\nInsert something in the array:")

    for i, char in enumerate(word):
        if i == len(vetor):
            break
        vetor[i] = char

    for i in range(len(vetor), 0, -1):
        vetorInvertido.append(vetor[i-1])
    print(vetorInvertido)

    return 0


n = int(input("Size of char array: "))
cria_vetor_invertido(n)

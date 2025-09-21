vetor = []
aux = 0

for i in range(4):
    nome = input(f'Nome {i+1}:')
    vetor.append(nome)


for j in vetor:
    aux += 1
    for k in range(aux, len(vetor)):
        print(f'{j} | {vetor[k]}')

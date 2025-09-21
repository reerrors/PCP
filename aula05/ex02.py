def exibir_notas(n):
    total_notas = 0
    vetor_return = []
    vetor_notas = []
    menores = 0
    maiores = 0
    iguais = 0

    for i in range(n):
        nota = float(input(f"nota {i+1}:"))
        total_notas += nota
        vetor_notas.append(nota)
    media = total_notas/n
    vetor_return.append(media)

    for notas in vetor_notas:
        if notas > vetor_return[0]:
            maiores += 1
        elif notas == vetor_return[0]:
            iguais += 1
        elif notas < vetor_return[0]:
            menores += 1
    vetor_return.append(maiores)
    vetor_return.append(iguais)
    vetor_return.append(menores)
    return vetor_return


num_alunos = int(input("Número de alunos: "))

vetor = exibir_notas(num_alunos)
print(f'\nMédia: {vetor[0]}')
print(f'Notas Acima: {vetor[1]}')
print(f'Notas iguais: {vetor[2]}')
print(f'Notas abaixo: {vetor[3]}')

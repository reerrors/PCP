def soma_vetor(n):
    vetor = []
    soma = 0

    for i in range(n):
        num = int(input(f"inpunt number {i+1}:"))
        vetor.append(num)

    for numero in vetor:
        soma += numero

    return soma, vetor


qtd = int(input("Quantos números que somar?"))
vetor_return = soma_vetor(qtd)
print(f'\ntotal = {vetor_return[0]}')
print(f'{vetor_return[1]}')

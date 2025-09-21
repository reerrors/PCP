vetor = [
    ["jan", "fev", "mar", "abri", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"],
    [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
]

i = 0
for j in range(12):
    print(f'o mês {vetor[i][j]} tem {vetor[i+1][j]} dias.')

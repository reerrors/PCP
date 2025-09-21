vetor = []
cont = 0

while True:
    nome = input(f"Name {cont+1}: ")
    if nome == "":
        break
    vetor.append(nome)
    cont += 1

for nome in reversed(vetor):
    print(nome)

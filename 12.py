l = int(input('Digite o numero de linhas:'))
c = int(input('Digite o numero de colunas:'))

for j in range(l):
    linha = []
    for i in range(c):
        linha.append(0)
    matriz.append(linha)

    print(matriz)
matriz = []
for l in range(0,3):
    colunas=[]
    for c in range(0,3):
        elemento = int(input(f'Digite o elemento a({l+1},{c+1}) da matriz: '))

        colunas.append(elemento)
        if len(colunas) == 3:
            matriz.append(colunas)

count = 0
soma = 0
for linhas in matriz:
    count = 0
    for elementos in linhas:
        if elementos == linhas[0]:
            print(f'|  {elementos}',end='')
        elif elementos == linhas[2]:
            print(f'  {elementos}  |',end='')
        else:
            print(f'  {elementos}',end='')
        count += 1
        soma += elementos
        if count == 3:
            print('')

valoresmenores = min(matriz)
valoresmaiores = max(matriz)
print(f'O menor valor da matriz é {min(valoresmenores)}')
print(f'O maior valor da matriz é {max(valoresmaiores)}')
print(f'A soma de todos os elementos da matriz é:  {soma}')
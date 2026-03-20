ordem = int(input("Digite a ordem da matriz: "))
matrizdiagonal = []
def imprimirmatriz(matriz):
    for l in range(len(matriz)):
        print(f'|',end='')
        for j in range(len(matriz[0])):
            print(f'{matriz[l][j]:4}',end='')
        print(f' |',end='\n')

for i in range(0,ordem):
    linha = []
    for j in range(0,ordem):
        if i == j:
            elemento = int(input("Digite um elemento: "))
            linha.append(elemento)
            elemento = 0
        else:
            linha.append((0))
    matrizdiagonal.append(linha)

imprimirmatriz(matrizdiagonal)


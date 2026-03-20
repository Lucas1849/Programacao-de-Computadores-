def imprimirmatriz(matriz):
    for l in range(len(matriz)):
        print(f'|',end='')
        for j in range(len(matriz[0])):
            print(f'{matriz[l][j]:4}',end='')
        print(f' |',end='\n')


n = int(input("Digite a ordem: "))
matriz = []
for i in range(0,n):
    linha = []
    for j in range(0,n):
        elemento = int(input("Digite um elemento: "))
        linha.append(elemento)
        elemento = 0
    matriz.append(linha)

linhamatriz = len(matriz)
colunamatriz = len(matriz[0])
matriztransposta = []

for i in range(0,linhamatriz):
    linhatransposta = []
    for j in range(0,colunamatriz):
        linhatransposta.append(matriz[j][i])
    matriztransposta.append(linhatransposta)

imprimirmatriz(matriz)
print("="*30)
imprimirmatriz(matriztransposta)
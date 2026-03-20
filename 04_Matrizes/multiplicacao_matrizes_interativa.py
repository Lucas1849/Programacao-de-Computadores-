def matriz():
    i = int(input("Entre com o número de linhas: "))
    j = int(input("Entre com o número de colunas: "))
    matriz = []
    for l in range(0,i):
        colunas=[]
        for c in range(0,j):
            elemento = int(input(f'Digite o elemento a({l+1},{c+1}) da matriz: '))

            colunas.append(elemento)
            if len(colunas) == j:
                matriz.append(colunas)
    return matriz
def imprimirmatriz(matriz):
    for l in range(len(matriz)):
        print(f'|',end='')
        for j in range(len(matriz[0])):
            print(f'{matriz[l][j]:4}',end='')
        print(f' |',end='\n')


a = matriz()
imprimirmatriz(a)
b = matriz()
imprimirmatriz(b)
matrizlinha = []
matrizelemento = []
elemento = 0

count = 0
soma = 0
if len(a[0]) == len(b):
    print("Pode multiplicar")
    for l in range(0,len(a)):
        for c in range(0,len(b[0])):
            for k in range(0,len(a[0])):
                elemento += a[l][k] * b[k][c]
                soma += elemento
                elemento = 0
                count += 1
            matrizelemento.append(soma)
            soma = 0
        matrizlinha.append(matrizelemento)
        matrizelemento = []
else:
    print("Não é possível multiplicar essas matrize")

print("A multiplicação dessas matrizes é: ")
imprimirmatriz(matrizlinha)
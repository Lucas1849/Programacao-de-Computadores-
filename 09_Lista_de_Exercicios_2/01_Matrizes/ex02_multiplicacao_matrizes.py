def criacaomatriz(matriz):
    linhas = int(input("Digite o número de linhas: "))
    colunas = int(input("Digite o número de colunas: "))
    for l in range(linhas):
        matriztemp = []
        for c in range(colunas):
            elemento = int(input(f'Digite o elemento a{l+1}{c+1}: '))
            matriztemp.append(elemento)
        matriz.append(matriztemp)
    return matriz

def multimatrizes(matriz1,matriz2):
    matrizresultado = []
    if len(matriz1[0]) == len(matriz2):
        for l in range(len(matriz1)):
            matriztemp = []
            for c in range(len(matriz2[0])):
                elemento = 0
                for k in range(len(matriz2)):
                    multiplicar = matriz1[l][k] * matriz2[k][c]
                    elemento += multiplicar
                matriztemp.append(elemento)
            matrizresultado.append(matriztemp)
        return matrizresultado
    else:
        print("Não é possível multiplicar essas matrizes")

def imprimirmatriz(matriz):
    for l in range(len(matriz)):
        print(f'| ',end='')
        for c in range(len(matriz[0])):
            print(f'{matriz[l][c]} ',end='')
        print(f'|',end='\n')




matrizA = []
matrizB = []
imprimirmatriz(criacaomatriz(matrizA))
imprimirmatriz(criacaomatriz(matrizB))
print(f'{"Matriz resultado":-^30}')
imprimirmatriz(multimatrizes(matrizA,matrizB))

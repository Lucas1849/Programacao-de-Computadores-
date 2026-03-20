def multiplicacaomatrizes(matriz1,matriz2):
    matrizmulti = []
    if len(matriz1[0]) == len(matriz2):
        for l in range(len(matriz1)):
            matriztemp = []
            for c in range(len(matriz2[0])):
                soma = 0
                for k in range(len(matriz2[0])):
                    elemento = matriz1[l][k] * matriz2[k][c]
                    soma += elemento
                matriztemp.append(soma)
            matrizmulti.append(matriztemp)
        print(matrizmulti)
    else:
        print(f'Não é possível multiplicar essas matrizes')

multiplicacaomatrizes([[1,2],[3,4]], [[5,6],[7,8]])
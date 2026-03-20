def soma_diagonal(matriz):
    if len(matriz) == len(matriz[0]):
        soma = 0
        for l in range(len(matriz)):
            elemento = matriz[l][l]
            soma += elemento
        print(soma)
    else:
        print(f'A matriz possui número de linhas diferente de número de colunas')

soma_diagonal([[1,2,3],[3,4,6],[5,7,3]])
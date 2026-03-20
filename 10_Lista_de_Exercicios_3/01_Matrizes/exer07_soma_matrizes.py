def somamatrizes(matriz1,matriz2):
    matrizsoma = []
    for l in range(len(matriz1)):
        matriztemp = []
        for c in range(len(matriz1[0])):
            elemento = matriz1[l][c] + matriz2[l][c]
            matriztemp.append(elemento)
        matrizsoma.append(matriztemp)

    for l in range(len(matrizsoma)):
        print(f'|',end='')
        for c in range(len(matrizsoma[0])):
            print(f'{matrizsoma[l][c]:4} ',end='')
        print(f'|',end='\n')


matriza = [[1,2,3],[4,5,6]]
matrizb = [[1,2,3],[4,5,6]]
somamatrizes(matriza,matrizb)
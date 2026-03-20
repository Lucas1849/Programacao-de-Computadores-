matriz1 = [[1,2,4],[2,5,3],[3,6,2]]
matriz2 = [[4,6,5],[6,3,6],[5,5,3]]
matrizsoma = []

for i in range(len(matriz1)):
    resultado = [a + b for a, b in zip(matriz1[i],matriz2[i])]
    matrizsoma.append(resultado)

print(matrizsoma)
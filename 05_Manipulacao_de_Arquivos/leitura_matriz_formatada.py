matrizlin =  []
matriz = open("matriz.txt",'r')
linhas = matriz.readlines()

try:
    for l in linhas:
        coluna = l.split()
        matrizlin.append(coluna)
        coluna = 0
    matriz.close()
    for i in range(len(matrizlin)):
        print("|",end='')
        for j in range(len(matrizlin[0])):
            print(f'  {int(matrizlin[i][j]):4}  ',end='')
        print("|",end='\n')
except FileNotFoundError:
    print(f'O arquivo não foi encontrado')
except Exception as e:
    print(f'Ocorreu um erro {e}')

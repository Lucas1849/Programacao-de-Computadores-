matrizlinha = []
def transposta(m):
    print("Matriz Transposta: ")
    for l in range(0,len(m)):
        print('| ',end='')
        for c in range(0 ,len(m[0])):
            print(f'{int(m[c][l])} ',end='')
        print('|',end='\n')
def imprimirmatriz(m):
    for l in range(0,len(m)):
        print('| ',end='')
        for c in range(0,len(m[0])):
            print(f'{int(m[l][c])} ',end='')
        print('|',end ='\n')
try:
    with open("matriz.txt",'r') as matriz:
        linhas = matriz.readlines()
        for l in linhas:
            coluna = l.split()
            matrizlinha.append(coluna)
except FileNotFoundError:
    print("Erro ao abrir o arquivo")
except Exception as e:
    print(f'Ocorreu um erro {e}')
print("Matriz:")
imprimirmatriz(matrizlinha)
transposta(matrizlinha)
def transposta(matriz):
    transposta = []
    for l in range(len(matriz[0])):
        matriztemp = []
        for c in range(len(matriz)):
            elemento = matriz[c][l]
            matriztemp.append(elemento)
        transposta.append(matriztemp)
    for j in range(0,len(transposta)):
        print(f'|',end='')
        for e in range(len(transposta[0])):
            print(f'{int(transposta[j][e]):4}  ',end='')
        print(f'|',end='\n')

matrizA = []
with open("matriz",'r') as matriztemp:
    linha = matriztemp.readlines()

for l in linha:
    elemento = l.split()
    matrizA.append(elemento)

transposta(matrizA)
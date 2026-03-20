matriz = [[1,2,3], [3,3,3], [6,6,6]]

with open('matriz.txt', 'r') as arquivo:
    for i in matriz:
        arquivo.read(int(i) +'\n')

print(arquivo)


for i in range (0,3):
    print('[', end='')
    for j in range (0,3):
        print(f'{matriz[i][j]:>4}', end=' ')
    print(']')
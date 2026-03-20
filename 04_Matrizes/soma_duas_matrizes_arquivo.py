def ler_duas_matrizes(nomearquivo):
    with open(nomearquivo,'r') as arquivo:
        conteudo = arquivo.read()

    blocos = conteudo.split('\n\n')

    matriz1 = [list(map(float, linhas.split())) for linhas in blocos[0].strip().split('\n')]
    matriz2 = [list(map(float, linhas.split())) for linhas in blocos[1].strip().split('\n')]

    return matriz1,matriz2

def somarduasmatrizes(matriz1, matriz2):
    matrizsoma = []
    for l in range(len(matriz1)):
        matriztemporaria = []
        for c in range(len(matriz1[0])):
            elemento = matriz1[l][c] + matriz2[l][c]
            matriztemporaria.append(elemento)
            elemento = 0
            print(matriztemporaria)
        matrizsoma.append(matriztemporaria)
    return matrizsoma

def imprimirmatriz(matriz):
    for l in range(len(matriz)):
        print(f'|',end='')
        for c in range(len(matriz[0])):
            print(f'{matriz[l][c]:6}',end='')
        print(f'|',end='\n')
def main():
    nome_arquivo = input("Digite o nome do arquivo: ")
    try:
        A,B = ler_duas_matrizes(nome_arquivo)
        print(A)
        print(B)
        C = somarduasmatrizes(A,B)
        print(C)
        imprimirmatriz(C)
    except Exception as e:
        print(f'Ocorreu um erro {e}')

if __name__ == "__main__":
    main()
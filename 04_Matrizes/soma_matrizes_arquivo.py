def ler_matrizes_arquivo(nome_arquivo):
    matrizes = []
    try:
        with open(nome_arquivo, 'r') as arquivo:
            linhas = arquivo.readlines()
            matriz = []
            for linha in linhas:
                # Verifica se a linha é vazia, indicando o fim de uma matriz
                if not linha.strip():
                    matrizes.append(matriz)
                    matriz = []
                else:
                    elementos = [int(elemento) for elemento in linha.strip().split()]
                    matriz.append(elementos)

            # Adiciona a última matriz
            if matriz:
                matrizes.append(matriz)

        return matrizes

    except FileNotFoundError:
        print(f"O arquivo '{nome_arquivo}' não foi encontrado.")
        return None
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return None


def imprimir_matriz(matriz):
    if matriz:
        for linha in matriz:
            print(' '.join(map(str, linha)))


def somar_matrizes(matriz1, matriz2):
    if matriz1 and matriz2 and len(matriz1) == len(matriz2) and len(matriz1[0]) == len(matriz2[0]):
        resultado = []
        for i in range(len(matriz1)):
            linha_resultado = [a + b for a, b in zip(matriz1[i], matriz2[i])]
            resultado.append(linha_resultado)
        return resultado
    else:
        print("As matrizes não têm o mesmo tamanho.")
        return None


# Substitua 'matrizes.txt' pelo nome do seu arquivo contendo as duas matrizes
nome_arquivo = ('matrizes.txt')

# Leia as matrizes
matrizes = ler_matrizes_arquivo(nome_arquivo)

# Verifica se há pelo menos duas matrizes no arquivo
if matrizes and len(matrizes) >= 2:
    resultado_soma = somar_matrizes(matrizes[0], matrizes[1])
    # Chama a função para imprimir a matriz resultante na tela
    if resultado_soma:
        print("Matriz Resultante da Soma:")
        imprimir_matriz(resultado_soma)
else:
    print("O arquivo não contém pelo menos duas matrizes.")

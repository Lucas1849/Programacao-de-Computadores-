def ler_matrizes_do_arquivo(nome_arquivo):
    with open(nome_arquivo, 'r') as arquivo:
        conteudo = arquivo.read().strip()

    blocos = conteudo.split('\n\n')
    print(blocos)

    if len(blocos) < 2:
        raise ValueError("O arquivo deve conter duas matrizes separadas por uma linha em branco.")

    # Lê e converte as matrizes em listas de listas de números (floats)
    matriz1 = [list(map(float, linha.strip().split())) for linha in blocos[0].split('\n')]
    matriz2 = [list(map(float, linha.strip().split())) for linha in blocos[1].split('\n')]

    return matriz1, matriz2


def multiplicar_matrizes(A, B):
    linhas_A = len(A)
    colunas_A = len(A[0])
    linhas_B = len(B)
    colunas_B = len(B[0])

    if colunas_A != linhas_B:
        raise ValueError("Número de colunas da primeira matriz deve ser igual ao número de linhas da segunda.")
    # Em Python, a palavra-chave raise é usada para lançar (ou disparar) uma exceção.
    # Isso interrompe o fluxo normal do programa e passa o controle para o mecanismo
    # de tratamento de exceções (try/except).

    # Cria a matriz resultado preenchida com zeros
    resultado = [[0 for _ in range(colunas_B)] for _ in range(linhas_A)]  # A matriz é composta por lista de lista

    # Multiplicação de matrizes
    for i in range(linhas_A):
        for j in range(colunas_B):
            for k in range(colunas_A):
                resultado[i][j] += A[i][k] * B[k][j]

    return resultado


def escrever_resultado_no_arquivo(nome_arquivo, resultado):
    with open(nome_arquivo, 'a') as arquivo:
        arquivo.write('\n\n# Resultado da multiplicação:\n')
        for linha in resultado:
            linha_str = ' '.join(f'{num:g}' for num in linha)
            arquivo.write(linha_str + '\n')


# {num:g} faz: O g escolhe entre notação decimal normal (f) e notação científica (e),
# dependendo do valor e do número de dígitos significativos.
# Ele remove zeros à direita e o ponto decimal desnecessário.
# Mostra até 6 dígitos significativos por padrão (pode ser mudado com precisão, como :.8g).

def imprimir_matriz(matriz):
    for linha in matriz:
        print(' '.join(f'{num:g}' for num in linha))


def main():
    nome_arquivo = input("Digite o nome do arquivo de texto com as matrizes: ")

    try:
        A, B = ler_matrizes_do_arquivo(nome_arquivo)

        resultado = multiplicar_matrizes(A, B)

        print("\nResultado da multiplicação:")
        imprimir_matriz(resultado)

        escrever_resultado_no_arquivo(nome_arquivo, resultado)
        print(f"\nResultado adicionado ao arquivo '{nome_arquivo}'.")

    except FileNotFoundError:
        print("Arquivo não encontrado.")
    except ValueError as e:
        print(f"Erro: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")


if __name__ == "__main__":
    main()

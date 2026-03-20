import sys
import locale


def main():
    # Mesmo check do C: espera 3 argumentos (programa + 2 caminhos)
    if len(sys.argv) != 3:
        print(f"Número de parametros ({len(sys.argv)}) inválido.")
        sys.exit(2)

    src, dst = sys.argv[1], sys.argv[2]

    # Usando a codificação preferida do SO
    encoding = locale.getpreferredencoding(False)

    try:
        with open(src, "r", encoding=encoding, errors="replace") as orig, \
                open(dst, "w", encoding=encoding, errors="replace") as dest:
            print(f'Copiando "{src}" para "{dst}".')
            for linha in orig:  # lê linha a linha (como fgets)
                dest.write(linha)  # escreve a linha no destino
    except OSError:
        print("Erro ao abrir arquivo.")
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()


import sys


def main():
    # Espera 3 argumentos: programa, origem, destino
    if len(sys.argv) != 3:
        print(f"Número de parametros ({len(sys.argv)}) inválido.")
        sys.exit(2)

    src, dst = sys.argv[1], sys.argv[2]

    try:
        with open(src, "rb") as orig, open(dst, "wb") as dest:
            print(f'Copiando "{src}" para "{dst}".')
            while True:
                bloco = orig.read(1024)  # lê até 1024 bytes por vez
                if not bloco:
                    break
                dest.write(bloco)
    except OSError:
        print("Erro ao abrir arquivo.")
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()
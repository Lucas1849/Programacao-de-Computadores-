count = 1
acumulador = 0
produto = 1
n = int(input("Digite um número: "))
while count <= n:
    if n < 0 or n >100:
        print("Valor inválido")
        n = int(input("Digite um número(0-100): "))
    else:
        acumulador += count
        produto *= count
        count += 1
print(f'A soma é {acumulador}')
print(f'O produtório é {produto}')
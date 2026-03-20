contadorn = 1
contadorpar = 0
somapar = 0
print(f'{"=" * 65}')
n = int(input("Entre com n: "))
while True:
    if n < 2 or n > 50:
        print("Número inválido")
        print("Entre com n > 2 e n < 50")
        n = int(input("Entre com n: "))
        continue
    else:
        numero = int(input(f'Entre com o número {contadorn}: '))
        print(f'{numero:>5}')
        if numero % 2 == 0:
            somapar += numero
            contadorpar += 1
        contadorn += 1
        if contadorn > n:
            break

media = somapar/contadorpar
msg = f'A média dos números pares digitados é: {media}'
print("="*65)
print(f'{msg:=^65}')
print("="*65)
#Entra com 100 números, calcula e mostra a soma.
soma = 0
for n in range(1,101):
    numeros = float(input("Digite umvalor: "))
    soma = soma + n
    print(f'A soma dos valores é {soma}')
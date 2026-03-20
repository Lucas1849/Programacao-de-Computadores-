from funcoes import interface

interface(8)

primeiro = int(input("Entre com o 1º número: "))
maior = primeiro
menor = primeiro
for n in range(2,101):
    numeros = int(input(f'Entre com  o {n}º numero: '))
    if numeros > maior:
        maior = numeros
    elif numeros < menor:
        menor = numeros

print(f'O maior valor é {maior} o menor valor é {menor}')
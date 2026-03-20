qntdnumeros = int(input("Entre com n: "))
while qntdnumeros < 2 or qntdnumeros > 100:
    print("Quantidade de elementos inválida")
    qntdnumeros = int(input("Entre com n: "))
primeiro = int(input("Digite o 1º número: "))
maior = primeiro
menor = primeiro
contador = 2
while True:
    numero = int(input(f'Digite o {contador}º número: '))
    if numero > maior:
        maior = numero
    elif numero < menor:
        menor = numero
    contador += 1
    if contador > qntdnumeros:
        break
    print(f'Menor número até o momento:  {menor}')
    print(f'Maior número até o momento:  {maior}')

print(f'Menor número digitado: {menor}')
print(f'Maior número digitado: {maior}')
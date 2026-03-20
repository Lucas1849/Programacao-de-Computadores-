from funcoes import interface
interface(20)
print(f'Digite numeros maiores que 0 para continuar e um numero negativo para parar')
primeiro = float(input("Digite um número: "))
menor = primeiro
while True:
    numero = float(input("Digite um número: "))
    if numero < 0:
        print(f'O menor número digitado é {menor}')
        break
    else:
        if numero < menor:
            menor = numero
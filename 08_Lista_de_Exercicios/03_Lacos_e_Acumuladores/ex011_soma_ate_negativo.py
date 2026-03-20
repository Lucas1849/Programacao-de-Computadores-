from funcoes import interface
interface(11)
soma = 0
while True:
    numero = int(input("Digite um número: "))
    soma += numero
    if numero < 0 or numero == 0:
        break
print(f'A soma dos valores é {soma}')
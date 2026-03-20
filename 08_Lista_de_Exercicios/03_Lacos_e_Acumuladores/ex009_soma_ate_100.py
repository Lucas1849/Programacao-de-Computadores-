from funcoes import interface
interface(9)
soma = 0
while soma < 100:
    numero = float(input("Digite um valor: "))
    soma += numero
print(f'A soma dos valores digitados foi: {soma}')
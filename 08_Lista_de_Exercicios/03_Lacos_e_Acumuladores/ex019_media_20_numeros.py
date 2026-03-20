from funcoes import interface
interface(19)
soma = 0
for n in range(0,20):
    numero = float(input("Digite um valor: "))
    soma += numero
    media = soma/20
print(f'A media dos numeros digitados é {media}')
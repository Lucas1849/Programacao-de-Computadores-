from funcoes import interface
interface(21)

altura = float(input("Digite a sua altura: "))
peso = float(input("Digite o seu peso: "))
imc = (peso/(altura**(2)))
if imc < 17:
    print(f'Você está magro.')
elif imc > 25:
    print(f'Você está em sobrepeso.')
else:
    print(f'Você está com o peso ideal')
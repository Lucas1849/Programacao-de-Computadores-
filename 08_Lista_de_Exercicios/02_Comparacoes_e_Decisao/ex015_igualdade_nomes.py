from funcoes import interface
interface(14)

nome1 = input("Digite um nome: ").lower()
nome2 = input("Digite outro nome: ").lower()
if nome1 == nome2:
    print(f'Os nomes são iguais! ')
else:
    print(f'Os nomes são diferentes ')
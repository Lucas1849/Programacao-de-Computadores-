from funcoes import interface
interface(23)

total = float(input("Valor total de vendas: "))
comissao = total*0.05
msg = "Vendas de agosto"
print(f'{"-"*56}')
print(f'\033[1m{"|":<20}{msg}{"|":>20}\033[m')
print(f'\033[1m{"|"}{"Total de vendas: R$"}{total:.2f}{"|":>20}\033[m')
print(f'\033[1m{"|"}{"Comissão: R$"}{comissao:.2f}{"|":>20}\033[m')
print(f'{"-"*56}')
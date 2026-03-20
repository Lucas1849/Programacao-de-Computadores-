from funcoes import interface
interface(22)

renda = float(input("Digite o valor da sua renda mensal em R$"))
if renda <= 3000:
    print(f'Você está isento do imposto de renda')
elif renda > 3000 and renda <= 5000:
    imposto = (renda - 3000)*0.1
    print(f'Seu imposto de renda é R${imposto}')
else:
    imposto = ((renda - 5000)*0.1) + ((renda - 5000)*0.15)
    print(f'Seu imposto de renda é R${imposto}')
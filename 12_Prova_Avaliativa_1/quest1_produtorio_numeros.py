qtd = int(input("Digite a quantidade de números: "))
while qtd < 1 or qtd > 99:
    qtd = int(input("Digite a quantidade de números: "))

multi = 1
for n in range(1,qtd+1):
    numeros = int(input(f'Digite o {n}ºnúmero: '))
    multi *= numeros

print(f'Produto: {multi}')
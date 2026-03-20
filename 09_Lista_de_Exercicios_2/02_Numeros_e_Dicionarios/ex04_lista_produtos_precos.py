produtos =[]
preços = []
soma = 0

while True:
    produto = input("Digite o nome do produto (vazio para parar): ")
    if produto == '':
        break
    preço = float(input("Digite o preço do produto: R$"))
    soma += preço
    produtos.append(produto)
    preços.append(preço)

print(f'Soma total dos preços R${soma}')
print(f'Media dos preço R${soma / len(preços)}')
while True:
    consulta = input("Digite o nome de um produto para consultar o preço: ")
    if consulta == '':
        break
    for i in range(len(produtos)):
        if consulta == produtos[i]:
            print(f'Preço do {consulta}: {preços[i]}')
        else:
            print("Produto não encontrado")




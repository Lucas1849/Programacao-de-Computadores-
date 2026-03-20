estado = dict()
brasil = list()
for i in range(3):
    estado['uf'] = str(input("Entre com unidade federativa: "))
    estado['sigla'] = str(input("Entre com a sigla: "))
    brasil.append(estado.copy())
print(brasil)


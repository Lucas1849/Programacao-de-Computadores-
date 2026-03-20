#já imagine a lista ordenada
#o programa busca_binaria exige a lista estar ordenada mas ele essencialmente não ordena a lista
def busca_binaria(lista,busca):
    começo = 0
    final = len(lista) - 1
    while começo <= final:
        meio = (começo + final) // 2
        if lista[meio] == busca:
            print(f'{busca} encontrada na posição {meio}')
            return
        elif lista[meio]< busca:
            começo = meio + 1
        else:
            final = meio - 1
    print(f'{busca} não encontrado')

lista = [2,6,4,8,3,213,2,7,5,3,8]
lista.sort()
numero = 2
posicao = busca_binaria(lista, numero)



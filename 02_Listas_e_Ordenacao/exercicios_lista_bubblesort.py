numeros = [1,2,5,2]
soma = 0
multi = 1
for i in numeros:
    soma += i
    multi *=i

print(soma)
print(multi)
def maior(lista):
    maior = max(lista)
    menor = min(lista)
    print(f'({maior},{menor})')

maior(numeros)

def bubblesort(lista):
    for i in range(len(lista)):
        for e in range(len(lista)):
            if lista[i] < lista[e]:
                lista[i],lista[e] = lista[e],lista[i]
    print(lista)

bubblesort(numeros)

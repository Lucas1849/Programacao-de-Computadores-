numeros = []
elementos = input("Digite os elementos da lista: ").split()
for e in range(len(elementos)):
    numeros.append(int(elementos[e]))
print(f'Lista antes da ordenação {numeros}')

for p in range(len(numeros)):
    for s in range(p,len(numeros)):
        if numeros[s] < numeros[p]:
            numeros[s],numeros[p] = numeros[p], numeros[s]

print(f'Lista ordenada {numeros}')



from funcoes import interface
interface(16)
elementos = []
for n in range(1, 6):
    numero = float(input(f'Digite o {n}º valor: '))
    elementos.append(numero)

for i in range(0,len(elementos)):
    for j in range(i,len(elementos)):
        if elementos[i] > elementos[j]:
            elementos[i], elementos[j] = elementos[j],elementos[i]
print(elementos)
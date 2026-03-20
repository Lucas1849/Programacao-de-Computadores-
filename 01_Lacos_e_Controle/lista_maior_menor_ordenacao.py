contador = 0
while True:
    quantidade = int(input("Quantidade de elementos: "))
    if quantidade < 2 or quantidade > 100:
        print("Quantidade de elementos inválida")
        continue
    else:
        elementos = []
        primeiro = int(input("Digite um elemento:  "))
        elementos.append(primeiro)
        maior = primeiro
        menor = primeiro
        while contador <= quantidade -2:
            numero = int(input("Digite um elemento: "))
            elementos.append(numero)
            if numero > maior:
                maior = numero
            if numero < menor:
                menor = numero
            contador += 1
    break
print(f'O maior elemento é {maior} e o menor elemento é {menor}')



def ordenador(lista):
    for i in range(0, len(lista)):
        for j in range(i,len(lista)):
            if lista[i] > lista[j]:
                lista[i], lista[j] = lista[j], lista[i]
    for k in range(0,len(lista)):
        print(lista[k],end=' ')

ordenador(elementos)
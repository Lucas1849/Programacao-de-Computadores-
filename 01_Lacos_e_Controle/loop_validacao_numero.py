while True:
    numero = int(input("Entre com um número que seja <= 100: "))
    if numero > 0 and numero <= 100:
        for i in range(1, numero +1):
            print(i)
        break
    else:
        print("Número inválido")
        continue
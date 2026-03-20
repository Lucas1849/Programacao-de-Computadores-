from math import sqrt
numero = int(input("Digite um número: "))
contador = 2
count = 0
if numero < 2:
    print(f'{numero} não é primo')
else:
    while contador <= numero:
        count = 0
        if contador == 2:
            print(f'{contador} é primo')
            contador += 1
        else:
            for i in range(2, int(sqrt(contador))+1):
                if contador%i == 0:
                    print(f'{contador} não é primo')
                    count += 1
                    break
            if count == 0:
                print(f'{contador} é primo')
            contador += 1

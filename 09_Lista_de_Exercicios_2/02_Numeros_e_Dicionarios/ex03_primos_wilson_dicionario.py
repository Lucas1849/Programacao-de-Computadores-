
def fatorial(numero):
    multi = 1
    for i in range(1,numero+1):
        multi *= i
    return multi
numero = int(input("Digite a quantidade de elementos: "))
primos = {}
for i in range(1,numero+1):
    if i == 1:
        primos[f'{i}'] = False
    elif ((fatorial((i-1)) + 1)% i) == 0:
        primos[f'{i}'] = True
    else:
        primos[f'{i}'] = False

print(primos)
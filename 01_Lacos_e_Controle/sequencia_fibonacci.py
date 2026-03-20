numeros = int(input("Digite a quantidade de números da sequência: "))
if numeros <= 0:
    print("Número de termos inválido.")
elif numeros == 1:
    sequencia = [0]
else:
    sequencia= [0,1]
    while len(sequencia) < numeros:
        proximo = sequencia[-1] + sequencia[-2]
        sequencia.append(proximo)

print(f'A sequencia de Fibonacci com {numeros} termos é: ',end='')
for i in sequencia:
    print(f'{i}',end=' ')


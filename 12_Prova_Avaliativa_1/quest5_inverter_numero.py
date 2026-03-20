numb = int(input("Digite um número: "))
numeroinvertido = ''
while True:
    numero = int(numb%10)
    concac = str(numero)
    if numero == 0:
        break
    numeroinvertido += concac
    numb = numb//10


print(f'Número invertido: {numeroinvertido}')
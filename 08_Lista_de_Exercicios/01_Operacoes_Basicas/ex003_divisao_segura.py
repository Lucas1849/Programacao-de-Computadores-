#Entre 2 números e, se o segundo não for zero, divide o primeiro pelo segundo.
while True:
    numerador = float(input("Digite o valor do númerador: "))
    denominador = float(input("Digite o valor do denominador: "))
    match denominador:
        case 0:
            print("INDETERMINADO")
            print("Digite os valores novamente !")
        case _:
            divisao = numerador / denominador
            print(f'A divisão de {numerador} por {denominador} é   {divisao}')
            break
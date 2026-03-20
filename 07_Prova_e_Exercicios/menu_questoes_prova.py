from time import sleep

def minimenu(numb):
    msg = "Questão " +str(numb)
    print("="*60)
    print(f'{msg: ^60}')
    print("="*60)
def questao1():
    minimenu(1)
    qtd = int(input("Digite a quantidade de números: "))
    while qtd < 1 or qtd > 99:
        qtd = int(input("Digite a quantidade de números: "))
    multi = 1
    for n in range(1, qtd + 1):
        numeros = int(input(f'Digite o {n}ºnúmero: '))
        multi *= numeros
    print(f'O produto é: {multi}')
    sleep(2)
def questao2():
    minimenu(2)
    nomecompleto = input("Nome: ")
    nomes = []
    conectores = ["do", "dos", "da", "das", "de"]
    nomeagora = ""
    for c in nomecompleto:
        if c != " ":
            nomeagora += c
        elif nomeagora != "":
            nomes.append(nomeagora)
            nomeagora = ""
    if nomeagora != "":
        nomes.append(nomeagora)
        nomeagora = ""

    nomeformatado = ''
    for n in nomes:
        if n == nomes[-1]:
            nomeformatado += n.capitalize()
        elif n in conectores:
            nomeformatado += n + " "
        else:
            nomeformatado += n[0].upper() + ". "

    print(nomeformatado)
    sleep(2)
def questao3():
    minimenu(3)
    base = int(input("Digite a base: "))
    expoente = int(input("Digite o expoente: "))
    multi = 1
    for i in range(1,expoente+1):
        multi *= base
    print(f'{base} elevado a {expoente} é: {multi}')
    sleep(2)

def questao4():
    minimenu(4)
    dia = int(input("Digite o número de dias: "))
    semanas = dia//7
    diasrestantes = dia%7
    print(f'Semanas: {semanas}')
    print(f'Dias: {diasrestantes}')
    sleep(2)
def questao5():
    minimenu(5)
    numb = int(input("Digite um número: "))
    numeroinvertido = ''
    while True:
        numero = int(numb % 10)
        concac = str(numero)
        if numero == 0:
            break
        numeroinvertido += concac
        numb = (numb - numb % 10) // 10
    print(f'O numero invertido é: {numeroinvertido}')
    sleep(2)

def main():
    while True:
        print("="*60)
        print(f'{"Menu prova": ^60}')
        print("="*60)
        print(f'1 - Questão 1\n'
              f'2 - Questão 2\n'
              f'3 - Questão 3\n'
              f'4 - Questão 4\n'
              f'5 - Questão 5\n'
              f'6 - Sair do programa')
        print("="*60)
        n = int(input("Digite sua opção: "))
        while n < 1 or n > 6:
            n = int(input("Digite sua opção: "))
        if n == 1:
            questao1()
        elif n == 2:
            questao2()
        elif n == 3:
            questao3()
        elif n == 4:
            questao4()
        elif n == 5:
            questao5()
        else:
            print(f'Programa encerrado')
            break

main()
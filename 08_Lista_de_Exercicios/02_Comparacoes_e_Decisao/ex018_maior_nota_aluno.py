from funcoes import interface
interface(18)
aluno1 = input("Digite o seu nome: ").capitalize()
nota1 = float(input("Digite sua nota: "))

aluno2 = input("Digite o seu nome: ").capitalize()
nota2 = float(input("Digite sua nota: "))

if nota1 > nota2:
    print(f'A nota do aluno {aluno1} é a maior nota.')
elif nota2 > nota1:
    print(f'A nota do aluno {aluno2} é a maior nota.')
else:
    print(f'Os alunos {aluno1} e {aluno2} tiraram a mesma nota.')

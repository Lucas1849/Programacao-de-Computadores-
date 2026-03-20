from funcoes import interface
interface(13)

a = float(input("Digite um dos lados do triângulo: "))
b = float(input("Digite outro lado do triângulo: "))
c = float(input("Digite outro lado do triângulo: "))
semiperi = (a +b +c)/2
area = (semiperi *(semiperi-a)*(semiperi-b)*(semiperi-c))**(1/2)
print(f'A área do triângulo é {area:.2f} u.a')
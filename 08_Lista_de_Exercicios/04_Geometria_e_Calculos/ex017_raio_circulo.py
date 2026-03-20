from funcoes import interface
interface(17)
area = float(input("Digite a área do circulo: "))
numbpi = 3.14
raio = ((area)/numbpi)**(1/2)
print(f'O raio do círculo é {raio:.2f}')
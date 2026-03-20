primeironome = input("Nome: ").lstrip().rstrip().strip()
nomedomeio = input("Nome do meio: ").split()
segundonome = ''
for i in nomedomeio:
    segundonome += i + ' '

sobrenome = input("Último nome: ").split()
ultimonome = ''
for i in sobrenome:
    ultimonome = ultimonome + i + ' '

segundonome.rstrip()
ultimonome.rstrip()
print(f'{primeironome} {segundonome}{ultimonome}')
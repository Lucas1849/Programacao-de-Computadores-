#Entra com 3 números e mostra o maior deles.
numb1, numb2, numb3 = map(float, input("Digite três números separados por espaço: ").split())
numeros = [numb1,numb2,numb3]
print(f'O maior valor é {max(numeros)}')

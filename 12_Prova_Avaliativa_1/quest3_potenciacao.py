base = int(input("Base: "))
expoente = int(input("Expoente: "))
numb = 1
for i in range(1,expoente+1):
    numb *= base

print(f'Produto: {numb} ')
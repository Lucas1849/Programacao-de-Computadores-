def palindromo(palavra):
    #Usando for para inverter a palavra
    invertida = ''
    for e in range(len(palavra)-1,-1,-1):
        invertida += palavra[e]
    if invertida == palavra:
        print(True)
    else:
        print(False)

palindromo('arara')
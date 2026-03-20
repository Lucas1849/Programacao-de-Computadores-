#codificação é se estiver abaixo de 93 eu somo 28 e se estiver acima de 93 eu subtraio 28

with open("texto",'r') as leitura:
    linhas = leitura.readlines()

destino = open("textocriptografado",'w')
for l in linhas:
    for c in l:
        textocodificado = ord(c)
        if textocodificado < 93:
            textocodificado += 29
            textocodificado = chr(textocodificado)
            destino.write(str(textocodificado))
        elif textocodificado > 93:
            textocodificado -= 29
            textocodificado = chr(textocodificado)
            destino.write(str(textocodificado))
destino.close()
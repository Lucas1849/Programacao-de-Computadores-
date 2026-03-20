def concatenararquivo(arquivo1,arquivo2,arquivodestino):
    with open(arquivo1,'r') as primeiro:
        info1 = primeiro.readlines()
    with open(arquivo2,'r') as segundo:
        info2 = segundo.readlines()
    with open(arquivodestino,'w') as destino:
        for i in info1:
            destino.write(i)
        destino.write('\n')
        for i in info2:
            destino.write(i)

concatenararquivo("pessoas","idades","cadastro")
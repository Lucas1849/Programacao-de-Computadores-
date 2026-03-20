def inverte_dicionario(dicionario):
    dictinvertido = {}
    for v,k in enumerate(dicionario):
        dictinvertido[f'{v}'] = k
    print(dictinvertido)


valores =  {'a':1,'b':2,'c':3,'d':4}
inverte_dicionario(valores)
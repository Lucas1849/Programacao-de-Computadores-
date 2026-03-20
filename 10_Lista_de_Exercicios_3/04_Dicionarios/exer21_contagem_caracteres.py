def conta_caracteres(palavra):
    contagem = {}
    for i in palavra:
        repeticao = 0
        for chaves in contagem.keys():
            if chaves == i:
                contagem[f'{i}'] += 1
                repeticao += 1
        if repeticao != 0:
            continue
        contagem[f'{i}'] = 1
    print(contagem)

conta_caracteres('hello')
def splitar(nome):
    nomes = []
    nomeagora = ""
    for c in nomecompleto:
        if c != " ":
            nomeagora += c
        elif nomeagora != "":
            nomes.append(nomeagora)
            nomeagora = ""
    if nomeagora != "":
        nomes.append(nomeagora)
        nomeagora = ""
    return nomes

nomecompleto = input("Digite seu nome completo: ")
conectores = ["do", "dos ", "da", "das", "de"]

nome_semEspac =  splitar(nomecompleto)
nomeformatado = ''
for n in nome_semEspac:
    if n == nome_semEspac[-1]:
        nomeformatado += " "+ n.capitalize()
    elif n in conectores:
        nomeformatado +=" " +  n
    else:
        nomeformatado += n[0].upper()+ "."

print(nomeformatado)

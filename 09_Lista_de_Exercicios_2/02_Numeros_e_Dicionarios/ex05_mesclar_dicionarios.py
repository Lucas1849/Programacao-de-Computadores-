def mesclardict(d1,d2):
    d1.update(d2)
    print(d1)

d1 = {'opa': 3,'facul': "UFU",'jogador': 10 }
d2 = {'tropa': 157,'rj':14,'jogador': 10}
mesclardict(d1,d2)
tempo = int(input("Digite o tempo em minutos: "))
horas = tempo//60
minutos = (tempo - horas*60)
print(f'{tempo}minutos são {horas:02}h e {minutos:02}minutos')
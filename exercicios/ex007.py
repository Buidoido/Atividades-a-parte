#bibliotecas
from random import randrange
#---------------------------CODE-------------------------------
nomec = input('Digite seu nome completo: ').upper()
partidas = int(input('Digite o numero total de partidas: '))
nicktag = randrange(1000, 9999)
print(f'Nick name: {nomec.split()[0]}#{nicktag}')
print(f'Total de letras contidas do nome: {len(nomec)-nomec.count(" ")}')
print(f'Você jogou {partidas} somando um total de {(partidas*35)//60} horas e {(partidas*35)%60} minutos jogados.')





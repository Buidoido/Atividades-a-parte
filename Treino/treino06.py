from math import ceil
distanciat = float(input('Distancia total da viagem em milhas: '))
valorg = float(input('Valor do galão hoje: '))
print(f'Você irá precisar de {ceil(distanciat/30)}')
print(f'Galões necessarios: {ceil(distanciat/30)} ${(distanciat/30)*valorg:.2f}')
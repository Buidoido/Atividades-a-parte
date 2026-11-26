from random import  randrange
from math import floor
nome = str(input('Digite o nome: ')).upper()
valor = float(input('Digite o valor da compra: '))
final = (f'{nome.strip()[0:3]}'+f'{randrange(100, 1000)}')
print(f'Ticket: {final},recebendo um desconto de 15% pagará: {floor(valor-(valor*0.15))}')
print(f'O nome completo contem santos: {'SANTOS' == nome}')

#BIBLIOTECAS USADAS
from random import randrange, choice
#COLETA DE DADOS
name = input('Digite o seu nome: ').upper()
data = input('Digite a sua data ou ano de nascimento: ').strip()
#GERADOR DE SENHAS
print(str(f'Senha: {name.split()[0][0:3]}{randrange(100, 1000)}{data[-2:]}{choice(['@','#','$','%','!'])}'))
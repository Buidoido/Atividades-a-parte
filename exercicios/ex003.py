tempo = int(input('Qual e o tempo total em segundo?'))
horas = tempo // 3600
sobra = tempo % 3600
minutos = sobra // 60
segundos = sobra % 60
print(f'O tempo ficou de {horas}h,{minutos}min e {segundos}s')
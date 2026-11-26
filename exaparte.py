distancia = float(input('Quantas Milhas foram percorridas: '))
velocidade = float(input('Qual a velocidade do carro: '))
tempos = (distancia / velocidade) * 60
hora = tempos // 60
minuto = tempos % 60
print(f'O tempo estimado: {hora:.1f} horas e {minuto:.1f} minutos.')

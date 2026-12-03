distancia = float(input('Quantas milhas seram percorridas: '))
gas = float(input('Quantas milhas o carro faz por galao: '))
valor = float(input('Qual o valor da gasolina hoje: '))
pgas = distancia / gas
total = pgas * valor
print(f'O carro vai necessitar de {pgas:.2f} galoes de combustivel e vao custar ${total:.2f}')
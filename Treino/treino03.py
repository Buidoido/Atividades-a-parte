speed = float(input('Velocidade atual: '))
if speed >80:
    print('MULTA POR EXCESSO DE VELOCIDADE')
    print('Você paga R$7,00 por cada km acima do speed ')
    print(f'Total a pagar: R${(speed-80)*7.0:.2f}')
else :
    print('Boa viagem, Dirija com segurança.')
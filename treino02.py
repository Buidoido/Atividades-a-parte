from random import shuffle
n1 = str(input('Primeiro passageiro: ')).upper().strip()
n2 = str(input('Segundo passageiro: ')).upper().strip()
n3 = str(input('Terceiro passageiro: ')).upper().strip()
lista = [n1.split()[0], n2.split()[0], n3.split()[0]]
shuffle(lista)
print(f'A ordem de embarque será: {lista}')
print(f'A quantidade de letra (E) no primeiro nome é: {n1.count('E')}')
print(f'O ultimo sobrenome do ultimo passageiro é: {n3.split()[-1]}')
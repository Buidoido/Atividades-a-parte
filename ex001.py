a = input('Digite algo: ')
print(f'O tipo primitivo dele é {type(a)}')
print(f'A frase está em maiusculo? {a.isupper()}')
print(f'A frase está em minusculo? {a.islower()}')
print(f'A frase contem numeros? {a.isnumeric()}')
print(f'A frase contem letras e numeros? {a.isalnum()}')
print(f'A frase só tem espaços? {a.isspace()}')
print(f'A fraze está capitalizada? {a.istitle()}')


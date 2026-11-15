lista = []
pares = []
impares = []
soun = ''
while soun != 'N':
    n = int(input('Digite um número: '))
    lista.append(n)
    if n % 2 == 0:
        pares.append(n)
    if n % 2 == 1:
        impares.append(n)
    soun = str(input('Quer continuar? [S/N]: ')).strip().upper()
print(f'''A lista completa é {lista}
A lista de pares é {pares}
A lista de impares é {impares}''')
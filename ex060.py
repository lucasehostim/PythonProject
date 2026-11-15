n = int(input('Digite um número para calcular seu fatorial: '))
n2 = n
print(f'Calculando {n}! = {n} x ', end='')
while n2 > 2:
    n2 -= 1
    n = n2 * n
    print(f'{n2}', end=' x ')
print(f'1 = {n}')
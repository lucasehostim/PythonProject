n = int(input('Digite um número: '))
count = 0
for c in range(n, 0, -1):
    if n % c == 0:
        print(f'\033[33m{c}', end=' ')
        count += 1
    else:
        print(f'\033[31m{c}', end=' ')
print('\033[m')
print(f'O número {n} foi dividido {count} vezes')
if count == 2:
    print(f'{n} é um número primo!!')
n = str(input('Digite um número: '))
print(f'Analisando o número {n}')
if len(n) == 1:
    print(f'Unidade: {n[-1]}')
if len(n) == 2:
    print(f'''Unidade: {n[-1]}
Dezena: {n[-2]}''')
if len(n) == 3:
    print(f'''Unidade: {n[-1]}
Dezena: {n[-2]}
Centena: {n[-3]}''')
if len(n) == 4:
    print(f'''Unidade: {n[-1]}
Dezena: {n[-2]}
Centena: {n[-3]}
Milhar: {n[-4]}''')

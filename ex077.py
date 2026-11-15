tupla =('APRENDER', 'PROGRAMAR', 'LINGUAGEM', 'PYTHON', 'CURSO', 'GRATIS', 'ESTUDAR', 'PRATICAR', 'TRABALHAR', 'MERCADO', 'PROGRAMADOR', 'FUTURO')
aeiou = ('A', 'E', 'I', 'O', 'U')
for p in tupla:
    print(f'Na palavra {p} temos', end=' ')
    for l in p:
        if l in aeiou:
            print(f'{l.lower()}', end= ' ')
    print()

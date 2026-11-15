n1 = float(input('Digite sua primeira nota: '))
n2 = float(input('Digite sua segunda nota: '))
media = (n1 + n2) / 2
print(f'Tirando {n1:.1f} e {n2:.1f} sua média se torna {media:.1f}')
if media < 5:
    print('REPROVADO!')
if media >= 5 and media < 7:
    print('RECUPERAÇÃO!')
if media >= 7:
    print('APROVADO!')
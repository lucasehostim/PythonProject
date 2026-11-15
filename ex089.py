lista = []
soun = ''
while soun != 'N':
    n = str(input('Nome: '))
    n1 = float(input('Nota 1: '))
    n2 = float(input('Nota 2: '))
    media = (n1 + n2) / 2
    lista.append([n, media, n1, n2])
    soun = str(input('Quer continuar? [S/N]: ')).strip().upper()
print('-'*20)
for k, n in enumerate(lista):
    print(f'{k} {n[0]:}    {n[1]}')
print('-'*20)
num = ''
while True:
    nota = int(input('Mostrar notas de qual aluno? [999 para parar]: '))
    if nota == 999:
        break
    print(f'As notas de {lista[nota][0]} são {lista[nota][2]} e {lista[nota][3]}')

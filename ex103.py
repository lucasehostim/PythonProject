def ficha(j='<desconhecido>', g=0):
    if j == '':
        j = '<desconhecido>'
    if g == '':
        g = 0
    print(f'O jogador {j} fez {g} gols no campeonato')
nome = str(input('Nome do jogador: '))
gols = str(input('Gols no campeonato '))
if gols.isnumeric():
    gols = int(gols)
else:
    gols = 0
ficha(nome, gols)

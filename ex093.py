dic = {}
nome = str(input('Nome do jogador: '))
dic['Nome'] = nome
total = 0
gols = []
partidas = int(input(f'Quantas partidas {nome} jogou? '))
for c in range(0, partidas):
    gol = int(input(f'Quantos gols na partida {c}? '))
    total += gol
    gols.append(gol)
dic['Gols'] = gols
dic['Total'] = total
print(dic)
print('-='*20)
for k, v in dic.items():
    print(f'O campo {k} tem o valor {v}')
print('-='*20)
print(f'O Zico jogou {partidas} partidas')
for k, v in enumerate(gols):
    print(f'Na partida {k} fez {v} gols')
print(f'Foi um total de {total} gols')
print('-='*20)
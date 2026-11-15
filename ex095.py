lista = []
dic = {}
gols = []
soun = ''
totalgols = 0
while soun != 'N':
    nome = str(input('Nome: ')).strip().capitalize()
    dic['Nome'] = nome
    partidas = int(input(f'Quantas partidas {nome} jogou? '))
    for c in range(0, partidas):
        gol = int(input(f'Quantos gols na partida {c+1}? '))
        gols.append(gol)
        totalgols += gol
    dic['Gols'] = gols.copy()
    dic['Totalgols'] = totalgols
    lista.append(dic.copy())
    dic.clear()
    gols.clear()
    totalgols = 0
    soun = str(input('Deseja continuar? [S/N]: ')).strip().upper()
print('-='*20)
for k, v in enumerate(lista):
    print(f'{k} {v['Nome']}   {v['Gols']}     {v['Totalgols']}')
n = ''
while n != 999:
    n = int(input('Mostrar dados de qual jogador? [999 para parar]: '))
    if n+1 <= len(lista):
        print(f'Levantamento do jogador {lista[n]['Nome']}')
        for k, g in enumerate(lista[n]['Gols']):
            print(f'No jogo {k+1} fez {g} gols')
    else:
        print('Esse jogador não está na lista!')
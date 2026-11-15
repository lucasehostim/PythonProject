from random import randint
from time import sleep
dic = {'Jogador1': randint(1, 6)
       , 'Jogador2': randint(1, 6)
       , 'Jogador3': randint(1, 6)
       , 'Jogador4': randint(1, 6)}
for k, v in dic.items():
    print(f'{k} tirou {v} no dado.')
    sleep(1)
dic_reverse = dict(sorted(dic.items(), key=lambda item: item[1], reverse=True))
c = 1
print('Ranking dos jogadores:')
for k, v in dic_reverse.items():
    print(f'{c}ªlugar: {k} com {v}.')
    c += 1

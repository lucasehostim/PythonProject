from random import randint
jogada_pc = randint(0, 2)
jogada_vc = int(input('''Suas opções:
[ 0 ] Pedra
[ 1 ] Papel
[ 2 ] Tesoura
Qual é a sua jogada? '''))
#empates
if jogada_vc == 0 and jogada_pc == 0:
    print('-=' * 10)
    print('Computador jogou Pedra')
    print('Jogador jogou Pedra')
    print('-=' * 10)
    print('Empate')
if jogada_vc == 1 and jogada_pc == 1:
    print('-=' * 10)
    print('Computador jogou Papel')
    print('Jogador jogou Papel')
    print('-=' * 10)
    print('Empate')
if jogada_vc == 2 and jogada_pc == 2:
    print('-=' * 10)
    print('Computador jogou Tesoura')
    print('Jogador jogou Tesoura')
    print('-=' * 10)
    print('Empate')
#computador jogou Pedra
if jogada_vc == 1 and jogada_pc == 0:
    print('-=' * 10)
    print('Computador jogou Pedra')
    print('Jogador jogou Papel')
    print('-=' * 10)
    print('Jogador venceu')
if jogada_vc == 2 and jogada_pc == 0:
    print('-=' * 10)
    print('Computador jogou Pedra')
    print('Jogador jogou Tesoura')
    print('-=' * 10)
    print('Computador venceu')
#computador jogou papel
if jogada_vc == 0 and jogada_pc == 1:
    print('-=' * 10)
    print('Computador jogou Papel')
    print('Jogador jogou Pedra')
    print('-=' * 10)
    print('Computador venceu')
if jogada_vc == 2 and jogada_pc == 1:
    print('-=' * 10)
    print('Computador jogou Papel')
    print('Jogador jogou Tesoura')
    print('-=' * 10)
    print('Jogador venceu')
#computador jogou Tesoura
if jogada_vc == 0 and jogada_pc == 2:
    print('-=' * 10)
    print('Computador jogou Tesoura')
    print('Jogador jogou Pedra')
    print('-=' * 10)
    print('Jogador venceu')
if jogada_vc == 1 and jogada_pc == 2:
    print('-=' * 10)
    print('Computador jogou Tesoura')
    print('Jogador jogou Papel')
    print('-='*10)
    print('Computador venceu')
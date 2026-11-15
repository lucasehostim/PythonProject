from random import randint
npc = randint(0, 10)
print('Acabei de pensar em um número de 0 a 10...')
print('Será que você consegue advivinhar qual foi?')
n = int(input('Qual é o seu palpite? '))
count = 1
while n != npc:
    if n > npc:
        n = int(input('Menos...tente novamente: '))
    if n < npc:
        n = int(input('Mais...tente novamente: '))
    count += 1
print(f'Acertou com {count} tentativas, parabéns...')
import random
from time import sleep
rn = random.randint(0, 5)
print('\033[34m-='*20)
print('Vou pensar em um número de 0 a 5. Tente adivinhar...')
print('-='*20)
n = int(input('Em qual número eu pensei?\033[m '))
print('\033[36mProcessando...\033[m')
sleep(1)
if n == rn:
    print('\033[32mParabéns, você acertou!!!')
else:
    print(f'\033[31mGanhei!!! eu pensei no número {rn}, e você escolheu {n}')
from random import randint
valores = []
maior = 0
menor = 9999999999999999
for c in range(0, 5):
    n = randint(1,10)
    if n > maior:
        maior = n
    if n < menor:
        menor = n
    valores.append(n)
print('Os valores sorteados foram: ',end= '')
for n in valores:
    print(n, end=' ')
print()
print(f'O maior valor sorteado foi {maior}')
print(f'O menor valor sorteado foi {menor}')

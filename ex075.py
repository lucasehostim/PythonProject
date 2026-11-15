valores = []
par = []
valores.append(int(input('Digite o primeiro valor: ')))
valores.append(int(input('Digite o segundo valor: ')))
valores.append(int(input('Digite o terceiro valor: ')))
valores.append(int(input('Digite o quarto valor: ')))
for v in valores:
    if v % 2 == 0:
        par.append(v)
print(f'O valor 9 apareceu {valores.count(9)} vezes')
if 3 in valores:
    print(f'O valor 3 apareceu na {valores.index(3)+1}ª posição')
else:
    print('Não há valor 3 na lista')
print(f'Os valores pares digitados foram: ', end='')
for v in par:
    print(v, end=' ')
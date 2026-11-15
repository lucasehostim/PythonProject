lista = []
count = 0
x = 0
y = 0
somapar = 0
soma3 = 0
maior = 0
for c in range(0,9):
    n = (int(input(f'Digite um valor para [{x}, {y}]: ')))
    lista.append(n)
    if n % 2 == 0:
        somapar += n
    y += 1
    if x == 1:
        if n > maior:
            maior = n
    if y == 3:
        soma3 += n
        x += 1
        y = 0
for i in lista:
    print(f'[{i:^5}]', end='')
    count += 1
    if count == 3:
        print()
        count = 0
#print(f'''[ {lista[0]} ][ {lista[1]} ][ {lista[2]} ]
#[ {lista[3]} ][ {lista[4]} ][ {lista[5]} ]
#[ {lista[6]} ][ {lista[7]} ][ {lista[8]} ]''')
print(f'''A soma dos valores pares é {somapar}
A soma dos valores da terceira coluna é {soma3}
O maior valor da segunda linha é {maior}''')
lista = []
count = 0
x = 0
y = 0
for c in range(0,9):
    lista.append(int(input(f'Digite um valor para [{x}, {y}]: ')))
    y += 1
    if y == 3:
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
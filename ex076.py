tupla = ('Lápis', 1.75,
         'Borracha', 2.00,
         'Caderno', 15.90,
         'Estojo', 25.00,
         'Tranferidor', 4.20,
         'Compasso', 9.99,
         'Mochila', 120.32,
         'Canetas', 22.30,
         'Livro', 34.90)
for c in tupla:
    if type(c) != float:
        print(f'{c}.................', end='')
    if type(c) == float:
        print(f'R${c}')

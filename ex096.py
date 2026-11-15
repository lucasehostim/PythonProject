def controle_terreno(x, y):
    print(f'A área de um terreno {x}x{y} é {x*y}')

print('Controle de terreno')
x = float(input('Largura(m): '))
y = float(input('Comprimento(m): '))
controle_terreno(x, y)
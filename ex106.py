def titulo(msg):
    print('~' * (len(msg) + 4))
    print(f'  {msg}')
    print('~' * (len(msg) + 4))


while True:
    titulo('SISTEMA DE AJUDA PYTHON')
    h = str(input('Função ou Biblioteca > '))
    if h == 'fim':
        break
    titulo(f'Acessando o manual do comando {h}')
    help(h)
titulo('Até logo!')